"""
웹 리서치 서비스

DuckDuckGo 검색 + LLM(Ollama tool calling 또는 폴백 요약)으로
씨앗 문서(.txt)를 자동 생성합니다.
"""

import os
import re
import sys
import uuid
import json
import threading
from io import StringIO
from contextlib import contextmanager
from datetime import datetime
from typing import Optional, Callable


@contextmanager
def _suppress_stdout():
    """DDGS 라이브러리의 verbose stdout 출력 억제"""
    old_stdout = sys.stdout
    old_stderr = sys.stderr
    sys.stdout = StringIO()
    sys.stderr = StringIO()
    try:
        yield
    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr

from ..utils.llm_client import LLMClient
from ..config import Config
from ..utils.logger import get_logger

logger = get_logger('mirofish.researcher')


class WebResearcher:
    """웹 조사 서비스"""

    def __init__(self):
        self.llm = LLMClient()
        self.upload_dir = Config.UPLOAD_FOLDER
        os.makedirs(self.upload_dir, exist_ok=True)

    # ------------------------------------------------------------------
    # 1. DuckDuckGo 검색
    # ------------------------------------------------------------------

    def search_web(self, query: str, max_results: int = 5) -> list:
        """DuckDuckGo로 웹 검색 (API 키 불필요)"""
        try:
            from duckduckgo_search import DDGS
        except ImportError:
            raise ImportError(
                "duckduckgo-search 패키지가 필요합니다.\n"
                "설치: cd backend && uv add duckduckgo-search"
            )

        def _clean(text: str) -> str:
            """HTML 태그와 과도한 공백 제거"""
            text = re.sub(r'<[^>]+>', ' ', text)
            text = re.sub(r'\s+', ' ', text).strip()
            return text[:800]  # 스니펫 최대 800자 제한

        results = []
        try:
            with _suppress_stdout(), DDGS() as ddgs:
                for r in ddgs.text(query, max_results=max_results, region='kr-kr'):
                    body = _clean(r.get('body', ''))
                    if not body:
                        continue
                    results.append({
                        'title': r.get('title', ''),
                        'body': body,
                        'href': r.get('href', '')
                    })
        except Exception as e:
            logger.warning(f"검색 오류 ({query}): {e}")
        return results

    # ------------------------------------------------------------------
    # 2. Ollama Tool Calling (지원 모델: llama3.1, llama3.2, mistral 등)
    # ------------------------------------------------------------------

    def _try_tool_calling(self, topic: str, on_progress: Optional[Callable] = None) -> Optional[str]:
        """
        Ollama tool calling으로 웹 검색 + 보고서 작성 시도.
        모델이 tool calling을 지원하지 않으면 None 반환.
        """
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "web_search",
                    "description": "웹에서 최신 정보를 검색합니다",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "검색할 키워드 또는 문장"
                            }
                        },
                        "required": ["query"]
                    }
                }
            }
        ]

        messages = [
            {
                "role": "system",
                    "content": (
                        "당신은 금융·시사 리서치 전문가입니다. "
                        "응답과 보고서는 반드시 자연스러운 한국어로 작성하세요. "
                        "web_search 도구를 최소 3회 이상 호출하여 다양한 관점에서 정보를 수집하세요. "
                        "수집이 완료되면 Markdown 형식의 상세 분석 보고서를 작성하세요. "
                        "보고서에는 주요 사실, 관련 인물/기업, 최근 동향, 시장 반응, "
                        "잠재적 시나리오를 포함해야 합니다."
                    )
            },
            {
                "role": "user",
                "content": f"다음 주제에 대해 철저히 조사해주세요: {topic}"
            }
        ]

        try:
            response = self.llm.client.chat.completions.create(
                model=self.llm.model,
                messages=messages,
                tools=tools,
                tool_choice="auto",
                max_tokens=4096
            )

            # Tool call 반복 처리
            max_iterations = 8
            iteration = 0
            while (
                response.choices[0].finish_reason == "tool_calls"
                and iteration < max_iterations
            ):
                iteration += 1
                tool_calls = response.choices[0].message.tool_calls
                messages.append(response.choices[0].message)

                for tc in tool_calls:
                    args = json.loads(tc.function.arguments)
                    query = args.get("query", topic)
                    if on_progress:
                        on_progress(f"🔍 검색 중: {query}")
                    logger.info(f"도구 호출: web_search({query})")

                    results = self.search_web(query)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": json.dumps(results, ensure_ascii=False)
                    })

                response = self.llm.client.chat.completions.create(
                    model=self.llm.model,
                    messages=messages,
                    tools=tools,
                    max_tokens=4096
                )

            return response.choices[0].message.content

        except Exception as e:
            logger.info(f"도구 호출 미지원, 폴백 사용: {e}")
            return None

    # ------------------------------------------------------------------
    # 3. 폴백: 직접 검색 후 LLM 요약
    # ------------------------------------------------------------------

    def _compile_report(self, topic: str, search_results: list) -> str:
        """검색 결과를 LLM으로 구조화된 보고서로 컴파일"""
        context = "\n\n".join([
            f"### {r['title']}\n출처: {r['href']}\n{r['body']}"
            for r in search_results if r.get('body')
        ])

        messages = [
            {
                "role": "system",
                "content": (
                    "당신은 전문 리서치 애널리스트입니다. "
                    "보고서는 반드시 자연스러운 한국어로만 작성하세요. "
                    "제공된 웹 검색 결과를 바탕으로 시뮬레이션 씨앗 문서를 작성하세요. "
                    "Markdown 형식으로 다음 섹션을 포함하세요:\n"
                    "## 1. 현황 요약\n"
                    "## 2. 주요 관련 인물/기업/기관\n"
                    "## 3. 최근 동향 및 이슈\n"
                    "## 4. 시장/여론 반응\n"
                    "## 5. 잠재적 시나리오\n"
                    "각 섹션은 구체적이고 상세하게 작성하세요."
                )
            },
            {
                "role": "user",
                "content": f"주제: {topic}\n\n수집된 검색 결과:\n{context}"
            }
        ]

        return self.llm.chat(messages, temperature=0.3, max_tokens=4096)

    # ------------------------------------------------------------------
    # 4. 메인 실행
    # ------------------------------------------------------------------

    def research(
        self,
        topic: str,
        extra_queries: list = None,
        on_progress: Optional[Callable] = None
    ) -> dict:
        """
        웹 리서치 실행 후 씨앗 문서 파일 저장.

        Returns:
            {'file_path': str, 'filename': str, 'content': str}
        """

        def progress(msg: str):
            logger.info(msg)
            if on_progress:
                on_progress(msg)

        progress(f"📋 조사 시작: {topic}")

        # 1단계: Ollama tool calling 시도
        progress("🤖 LLM Tool Calling 시도 중...")
        report_text = self._try_tool_calling(topic, on_progress=on_progress)

        # 2단계: 폴백 — 직접 검색 후 LLM 요약
        if not report_text:
            progress("💡 폴백 모드: 직접 검색 후 요약")
            queries = [topic] + (extra_queries or [])
            all_results = []

            for q in queries:
                progress(f"🔍 검색 중: {q}")
                results = self.search_web(q, max_results=5)
                all_results.extend(results)

            if not all_results:
                raise ValueError(
                    "검색 결과가 없습니다. 네트워크를 확인하거나 다른 주제를 입력해주세요."
                )

            progress(f"📝 {len(all_results)}개 결과로 보고서 생성 중...")
            report_text = self._compile_report(topic, all_results)

        # 3단계: 파일 저장
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_topic = "".join(c if c.isalnum() or c in ('-', '_') else '_' for c in topic[:30])
        filename = f"research_{safe_topic}_{timestamp}.txt"
        file_path = os.path.join(self.upload_dir, filename)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(f"# 자동 조사 보고서: {topic}\n")
            f.write(f"생성 시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(report_text)

        progress(f"✅ 완료: {filename}")

        return {
            'file_path': file_path,
            'filename': filename,
            'content': report_text
        }


# ------------------------------------------------------------------
# 비동기 태스크 관리
# ------------------------------------------------------------------

_tasks: dict = {}
_tasks_lock = threading.Lock()


def start_research_task(topic: str, extra_queries: list = None) -> str:
    """비동기 리서치 태스크 시작, task_id 반환"""
    task_id = str(uuid.uuid4())

    with _tasks_lock:
        _tasks[task_id] = {
            'status': 'running',
            'progress': [],
            'result': None,
            'error': None
        }

    def run():
        researcher = WebResearcher()

        def on_progress(msg: str):
            with _tasks_lock:
                _tasks[task_id]['progress'].append(msg)

        try:
            result = researcher.research(topic, extra_queries, on_progress=on_progress)
            with _tasks_lock:
                _tasks[task_id]['status'] = 'completed'
                _tasks[task_id]['result'] = result
        except Exception as e:
            logger.error(f"리서치 태스크 실패 ({task_id}): {e}")
            with _tasks_lock:
                _tasks[task_id]['status'] = 'failed'
                _tasks[task_id]['error'] = str(e)

    threading.Thread(target=run, daemon=True).start()
    return task_id


def get_research_task(task_id: str) -> Optional[dict]:
    with _tasks_lock:
        return _tasks.get(task_id)
