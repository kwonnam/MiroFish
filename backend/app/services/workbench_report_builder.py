"""
WorkbenchReport 완성 모듈

transformer.py가 생성한 WorkbenchReport의 top_conflict_points를
3단계 폴백 로직으로 채워 리포트를 완성한다.
"""

from backend.app.services.financial_adapter.schema import (
    WorkbenchReport, ConflictPoint, AuditStep, RedFlag
)


def build_workbench_report(report: WorkbenchReport) -> WorkbenchReport:
    """top_conflict_points를 산출하여 WorkbenchReport를 완성한다."""
    report.top_conflict_points = build_top_conflict_points(
        report.internal_audit_trace, report.red_flags
    )
    return report


def build_top_conflict_points(
    audit_trace: list[AuditStep],
    red_flags: list[RedFlag],
    max_count: int = 3,
) -> list[ConflictPoint]:
    """
    3단계 폴백 전략으로 상위 ConflictPoint 목록을 구성한다.

    Tier 1: audit_trace에서 conflict_point=True인 항목을 최대 max_count개 추출.
    Tier 2: 남은 슬롯을 agent_disagreement_score 내림차순 red_flags로 채운다.
    Tier 3: Tier 1·2 결과가 모두 비어 있으면 "empty" 단일 항목을 추가한다.

    Args:
        audit_trace: 내부 감사 트레이스 단계 목록 (List[AuditStep]).
        red_flags: 약세/위험 신호 목록 (List[RedFlag]).
        max_count: 반환할 최대 ConflictPoint 수. 기본값 3.

    Returns:
        완성된 ConflictPoint 목록 (최대 max_count개, 또는 empty 1개).
    """
    conflicts: list[ConflictPoint] = []

    # Tier 1 — audit_trace에서 conflict_point=True인 항목 추출
    for s in audit_trace:
        if s.conflict_point and len(conflicts) < max_count:
            conflicts.append(ConflictPoint(
                source_type="audit_conflict",
                topic=s.summary,
                bull_view="",
                bear_view="",
                why_it_matters=s.summary,
                disagreement_score=None,
                disagreement_sample_size=0,
            ))

    # Tier 2 — 남은 슬롯을 disagreement_score 상위 red_flags로 보완
    remaining = max_count - len(conflicts)
    if remaining > 0:
        fallbacks = sorted(
            red_flags,
            key=lambda f: f.agent_disagreement_score,
            reverse=True,
        )
        for f in fallbacks[:remaining]:
            conflicts.append(ConflictPoint(
                source_type="red_flag_fallback",
                topic=f.signal_indicator,
                bull_view="",
                bear_view=f.trigger_condition,
                why_it_matters=f.impact,
                disagreement_score=f.agent_disagreement_score,
                disagreement_sample_size=f.disagreement_sample_size,
            ))

    # Tier 3 — Tier 1·2 결과가 모두 비어 있으면 empty 항목 추가
    if not conflicts:
        conflicts.append(ConflictPoint(
            source_type="empty",
            topic="",
            bull_view="",
            bear_view="",
            why_it_matters="",
            empty_reason="분석 가능한 의견 분기점이 없습니다.",
        ))

    return conflicts
