"""
설정 관리
프로젝트 루트 디렉토리의 .env 파일에서 통합 설정을 로드
"""

import os
from urllib.parse import urlparse, urlunparse
from dotenv import load_dotenv

# 프로젝트 루트 디렉토리의 .env 파일 로드
# 경로: MiroFish/.env (backend/app/config.py 기준 상대 경로)
project_root_env = os.path.join(os.path.dirname(__file__), '../../.env')

if os.path.exists(project_root_env):
    load_dotenv(project_root_env, override=True)
else:
    # 루트 디렉토리에 .env가 없으면 환경 변수 로드 시도 (프로덕션 환경용)
    load_dotenv(override=True)


def normalize_llm_base_url(url: str) -> str:
    """
    OpenAI SDK를 사용하는 Ollama 연결은 /v1 엔드포인트가 필요하다.
    사용자가 홈페이지 URL이나 native /api 엔드포인트를 넣어도 안전하게 보정한다.
    """
    raw = (url or "").strip()
    if not raw:
        return "https://api.openai.com/v1"

    parsed = urlparse(raw)
    host = (parsed.netloc or "").lower()
    path = (parsed.path or "").rstrip("/")
    is_ollama_host = host in {"ollama.com", "localhost:11434", "127.0.0.1:11434"}

    if is_ollama_host and path in {"", "/api"}:
        return urlunparse(parsed._replace(path="/v1"))

    return raw


class Config:
    """Flask 설정 클래스"""

    # Flask 설정
    SECRET_KEY = os.environ.get('SECRET_KEY', 'mirofish-secret-key')
    DEBUG = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'

    # JSON 설정 - ASCII 이스케이프 비활성화 (\uXXXX 형식 대신 직접 표시)
    JSON_AS_ASCII = False

    # LLM 설정 (OpenAI 형식 통합 사용)
    LLM_API_KEY = os.environ.get('LLM_API_KEY')
    LLM_BASE_URL = normalize_llm_base_url(
        os.environ.get('LLM_BASE_URL', 'https://api.openai.com/v1')
    )
    LLM_MODEL_NAME = os.environ.get('LLM_MODEL_NAME', 'gpt-4o-mini')

    # Zep 설정
    ZEP_API_KEY = os.environ.get('ZEP_API_KEY')

    # 파일 업로드 설정
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '../uploads')
    ALLOWED_EXTENSIONS = {'pdf', 'md', 'txt', 'markdown'}

    # 텍스트 처리 설정
    DEFAULT_CHUNK_SIZE = 500  # 기본 청크 크기
    DEFAULT_CHUNK_OVERLAP = 50  # 기본 오버랩 크기

    # OASIS 시뮬레이션 설정
    OASIS_DEFAULT_MAX_ROUNDS = int(os.environ.get('OASIS_DEFAULT_MAX_ROUNDS', '10'))
    OASIS_SIMULATION_DATA_DIR = os.path.join(os.path.dirname(__file__), '../uploads/simulations')

    # OASIS 플랫폼 사용 가능 액션 설정
    OASIS_TWITTER_ACTIONS = [
        'CREATE_POST', 'LIKE_POST', 'REPOST', 'FOLLOW', 'DO_NOTHING', 'QUOTE_POST'
    ]
    OASIS_REDDIT_ACTIONS = [
        'LIKE_POST', 'DISLIKE_POST', 'CREATE_POST', 'CREATE_COMMENT',
        'LIKE_COMMENT', 'DISLIKE_COMMENT', 'SEARCH_POSTS', 'SEARCH_USER',
        'TREND', 'REFRESH', 'DO_NOTHING', 'FOLLOW', 'MUTE'
    ]

    # Report Agent 설정
    REPORT_AGENT_MAX_TOOL_CALLS = int(os.environ.get('REPORT_AGENT_MAX_TOOL_CALLS', '5'))
    REPORT_AGENT_MAX_REFLECTION_ROUNDS = int(os.environ.get('REPORT_AGENT_MAX_REFLECTION_ROUNDS', '2'))
    REPORT_AGENT_TEMPERATURE = float(os.environ.get('REPORT_AGENT_TEMPERATURE', '0.5'))

    @classmethod
    def validate(cls):
        """필수 설정 검증"""
        errors = []
        # LLM_API_KEY는 로컬 Ollama 사용 시 불필요 (base_url이 localhost인 경우 생략 가능)
        base = cls.LLM_BASE_URL or ""
        is_local = "localhost" in base or "127.0.0.1" in base
        if not cls.LLM_API_KEY and not is_local:
            errors.append("LLM_API_KEY 가 설정되지 않았습니다")
        if not cls.ZEP_API_KEY:
            errors.append("ZEP_API_KEY 가 설정되지 않았습니다")
        return errors
