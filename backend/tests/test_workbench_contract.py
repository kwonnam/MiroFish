"""
Financial Workbench 스키마 직렬화 계약 테스트

검증 대상:
- ConflictPoint.to_dict() 200자 절단
- EvidenceItem unknown → snippet 제거
- WorkbenchReport 전체 직렬화/역직렬화 라운드트립
- RedFlag disagreement_score 에지케이스
"""
import sys
import os

# Flask 의존성 로드를 피하기 위해 services 디렉터리를 직접 참조
_backend_dir = os.path.join(os.path.dirname(__file__), '..')
_services_dir = os.path.join(_backend_dir, 'app', 'services')
sys.path.insert(0, _services_dir)

from financial_adapter.schema import (
    RedFlag, EvidenceItem, AuditStep, ConflictPoint, WorkbenchReport
)


class TestConflictPoint:
    def test_why_it_matters_truncated_at_200(self):
        """200자 초과 시 절단되어야 한다"""
        cp = ConflictPoint(
            source_type="audit_conflict",
            topic="Test",
            bull_view="Bull",
            bear_view="Bear",
            why_it_matters="x" * 300,
        )
        result = cp.to_dict()
        assert len(result["why_it_matters"]) == 200

    def test_why_it_matters_under_200_untouched(self):
        """200자 이하는 원본 유지"""
        cp = ConflictPoint(
            source_type="audit_conflict",
            topic="Test",
            bull_view="Bull",
            bear_view="Bear",
            why_it_matters="short text",
        )
        result = cp.to_dict()
        assert result["why_it_matters"] == "short text"

    def test_empty_conflict_point(self):
        """source_type=empty인 ConflictPoint 직렬화"""
        cp = ConflictPoint(
            source_type="empty",
            topic="",
            bull_view="",
            bear_view="",
            why_it_matters="",
            empty_reason="분석 가능한 의견 분기점이 없습니다.",
        )
        result = cp.to_dict()
        assert result["source_type"] == "empty"
        assert result["empty_reason"] == "분석 가능한 의견 분기점이 없습니다."

    def test_disagreement_score_nullable(self):
        """disagreement_score가 None일 수 있다"""
        cp = ConflictPoint(
            source_type="audit_conflict",
            topic="T",
            bull_view="B",
            bear_view="R",
            why_it_matters="W",
            disagreement_score=None,
        )
        result = cp.to_dict()
        assert result["disagreement_score"] is None


class TestEvidenceItem:
    def test_unknown_license_hides_snippet(self):
        """license_status=unknown이면 snippet이 빈 문자열로 반환"""
        ei = EvidenceItem(
            source_uri="https://example.com/report.pdf",
            snippet="This is sensitive content that should be hidden",
            freshness="2026-03-15T00:00:00Z",
            license_status="unknown",
        )
        result = ei.to_dict()
        assert result["snippet"] == ""
        assert result["source_uri"] == "https://example.com/report.pdf"

    def test_public_license_shows_snippet(self):
        """license_status=public이면 snippet 그대로 노출"""
        ei = EvidenceItem(
            source_uri="https://example.com",
            snippet="Visible content",
            freshness="2026-03-15T00:00:00Z",
            license_status="public",
        )
        result = ei.to_dict()
        assert result["snippet"] == "Visible content"

    def test_api_licensed_shows_snippet(self):
        """license_status=api_licensed이면 snippet 노출"""
        ei = EvidenceItem(
            source_uri="https://api.example.com",
            snippet="API content",
            freshness="2026-03-15T00:00:00Z",
            license_status="api_licensed",
        )
        result = ei.to_dict()
        assert result["snippet"] == "API content"


class TestRedFlag:
    def test_default_values(self):
        """기본값 확인"""
        rf = RedFlag(
            trigger_condition="Market downturn",
            signal_indicator="AAPL",
            impact="High risk",
        )
        assert rf.agent_disagreement_score == 0.0
        assert rf.disagreement_sample_size == 0

    def test_to_dict_complete(self):
        """모든 필드가 직렬화되어야 한다"""
        rf = RedFlag(
            trigger_condition="Market downturn",
            signal_indicator="AAPL",
            impact="Bearish consensus: 3/5 analysts",
            agent_disagreement_score=0.35,
            disagreement_sample_size=5,
        )
        result = rf.to_dict()
        assert result["agent_disagreement_score"] == 0.35
        assert result["disagreement_sample_size"] == 5


class TestWorkbenchReport:
    def test_full_roundtrip(self):
        """to_dict → from_dict 라운드트립이 데이터를 보존해야 한다"""
        report = WorkbenchReport(
            event_summary="Analysis of AAPL, MSFT using 5 analysts",
            bull_case="Strong growth potential",
            red_flags=[
                RedFlag(
                    trigger_condition="Overvalued",
                    signal_indicator="AAPL",
                    impact="Bearish: 2/5",
                    agent_disagreement_score=0.2,
                    disagreement_sample_size=5,
                )
            ],
            evidence_graph=[
                EvidenceItem(
                    source_uri="https://example.com",
                    snippet="Some data",
                    freshness="2026-03-15",
                    license_status="public",
                )
            ],
            top_conflict_points=[
                ConflictPoint(
                    source_type="audit_conflict",
                    topic="Valuation",
                    bull_view="Undervalued",
                    bear_view="Overvalued",
                    why_it_matters="Core disagreement on DCF model",
                )
            ],
            user_visible_summary="Overall bullish with caveats",
            internal_audit_trace=[
                AuditStep(step=1, conflict_point=True, summary="[agent1] AAPL: bullish (80%)", agent_id="agent1")
            ],
            tickers=["AAPL", "MSFT"],
            analysts_used=["warren_buffett", "michael_burry"],
            generated_at="2026-03-15T14:00:00Z",
        )

        d = report.to_dict()
        restored = WorkbenchReport.from_dict(d)

        assert restored.event_summary == report.event_summary
        assert restored.bull_case == report.bull_case
        assert len(restored.red_flags) == 1
        assert restored.red_flags[0].signal_indicator == "AAPL"
        assert len(restored.evidence_graph) == 1
        assert len(restored.top_conflict_points) == 1
        assert restored.top_conflict_points[0].topic == "Valuation"
        assert len(restored.internal_audit_trace) == 1
        assert restored.tickers == ["AAPL", "MSFT"]
        assert restored.analysts_used == ["warren_buffett", "michael_burry"]

    def test_empty_report(self):
        """빈 리포트도 직렬화/역직렬화 가능해야 한다"""
        report = WorkbenchReport(event_summary="", bull_case="")
        d = report.to_dict()
        restored = WorkbenchReport.from_dict(d)
        assert restored.red_flags == []
        assert restored.top_conflict_points == []
        assert restored.tickers == []


class TestAuditStep:
    def test_to_dict(self):
        step = AuditStep(step=1, conflict_point=True, summary="Test", agent_id="agent1")
        result = step.to_dict()
        assert result["step"] == 1
        assert result["conflict_point"] is True
        assert result["agent_id"] == "agent1"

    def test_agent_id_optional(self):
        step = AuditStep(step=1, conflict_point=False, summary="Test")
        result = step.to_dict()
        assert result["agent_id"] is None
