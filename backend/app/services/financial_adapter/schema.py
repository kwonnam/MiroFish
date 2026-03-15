"""
Financial Workbench 도메인 계약 — 단일 진실 공급원 (Single Source of Truth)

모든 직렬화는 dataclass + to_dict() 패턴만 사용한다. Pydantic 배제.
MiroFish 코드베이스 전체의 직렬화 관례를 따른다.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class LicenseStatus(str, Enum):
    """증거 자료 라이선스 상태"""
    PUBLIC = "public"
    API_LICENSED = "api_licensed"
    UNKNOWN = "unknown"


class ConfidentialityMode(str, Enum):
    """데이터 처리 방식"""
    STATELESS_CLOUD = "stateless_cloud"
    LOCAL = "local"


@dataclass
class RedFlag:
    """약세/위험 신호 구조체"""
    trigger_condition: str
    signal_indicator: str
    impact: str
    agent_disagreement_score: float = 0.0
    disagreement_sample_size: int = 0

    def to_dict(self) -> dict:
        return {
            "trigger_condition": self.trigger_condition,
            "signal_indicator": self.signal_indicator,
            "impact": self.impact,
            "agent_disagreement_score": self.agent_disagreement_score,
            "disagreement_sample_size": self.disagreement_sample_size,
        }


@dataclass
class EvidenceItem:
    """증거 자료 항목"""
    source_uri: str
    snippet: str
    freshness: str          # ISO8601
    license_status: str = "unknown"
    summary_link: str = ""  # license_status=unknown 시 snippet 대체

    def to_dict(self) -> dict:
        d = {
            "source_uri": self.source_uri,
            "freshness": self.freshness,
            "license_status": self.license_status,
            "summary_link": self.summary_link,
        }
        # license_status=unknown이면 snippet 대신 요약+링크만 노출
        if self.license_status == LicenseStatus.UNKNOWN.value or self.license_status == "unknown":
            d["snippet"] = ""
        else:
            d["snippet"] = self.snippet
        return d


@dataclass
class AuditStep:
    """내부 감사 트레이스 단계"""
    step: int
    conflict_point: bool
    summary: str
    agent_id: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "step": self.step,
            "conflict_point": self.conflict_point,
            "summary": self.summary,
            "agent_id": self.agent_id,
        }


@dataclass
class ConflictPoint:
    """
    사용자 노출용 핵심 쟁점 구조체

    source_type:
      - "audit_conflict": 에이전트 간 의견 충돌에서 추출
      - "red_flag_fallback": 충돌 부족 시 disagreement_score 상위 red_flag에서 보완
      - "empty": 분석 가능한 쟁점 없음
    """
    source_type: str
    topic: str
    bull_view: str
    bear_view: str
    why_it_matters: str       # 최대 200자 (to_dict에서 강제 절단)
    disagreement_score: Optional[float] = None
    disagreement_sample_size: int = 0
    empty_reason: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "source_type": self.source_type,
            "topic": self.topic,
            "bull_view": self.bull_view,
            "bear_view": self.bear_view,
            "why_it_matters": self.why_it_matters[:200],  # 레이아웃 보호
            "disagreement_score": self.disagreement_score,
            "disagreement_sample_size": self.disagreement_sample_size,
            "empty_reason": self.empty_reason,
        }


@dataclass
class WorkbenchReport:
    """
    Financial Workbench 리포트 — 합의된 단일 구조

    transformer.py에서 생성되고 workbench_report_builder.py에서
    top_conflict_points가 채워져 완성된다.
    """
    event_summary: str
    bull_case: str
    red_flags: list = field(default_factory=list)            # List[RedFlag]
    evidence_graph: list = field(default_factory=list)        # List[EvidenceItem]
    top_conflict_points: list = field(default_factory=list)   # List[ConflictPoint], 최대 3건
    user_visible_summary: str = ""
    internal_audit_trace: list = field(default_factory=list)  # List[AuditStep]
    confidentiality_mode: str = "stateless_cloud"
    audience_scope: str = "non_personalized"
    tickers: list = field(default_factory=list)
    analysts_used: list = field(default_factory=list)
    generated_at: str = ""

    def to_dict(self) -> dict:
        return {
            "event_summary": self.event_summary,
            "bull_case": self.bull_case,
            "red_flags": [r.to_dict() for r in self.red_flags],
            "evidence_graph": [e.to_dict() for e in self.evidence_graph],
            "top_conflict_points": [c.to_dict() for c in self.top_conflict_points],
            "user_visible_summary": self.user_visible_summary,
            "internal_audit_trace": [a.to_dict() for a in self.internal_audit_trace],
            "confidentiality_mode": self.confidentiality_mode,
            "audience_scope": self.audience_scope,
            "tickers": self.tickers,
            "analysts_used": self.analysts_used,
            "generated_at": self.generated_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'WorkbenchReport':
        """딕셔너리에서 복원"""
        return cls(
            event_summary=data.get("event_summary", ""),
            bull_case=data.get("bull_case", ""),
            red_flags=[
                RedFlag(**rf) for rf in data.get("red_flags", [])
            ],
            evidence_graph=[
                EvidenceItem(**ei) for ei in data.get("evidence_graph", [])
            ],
            top_conflict_points=[
                ConflictPoint(**cp) for cp in data.get("top_conflict_points", [])
            ],
            user_visible_summary=data.get("user_visible_summary", ""),
            internal_audit_trace=[
                AuditStep(**a) for a in data.get("internal_audit_trace", [])
            ],
            confidentiality_mode=data.get("confidentiality_mode", "stateless_cloud"),
            audience_scope=data.get("audience_scope", "non_personalized"),
            tickers=data.get("tickers", []),
            analysts_used=data.get("analysts_used", []),
            generated_at=data.get("generated_at", ""),
        )
