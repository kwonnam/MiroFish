"""
Financial Adapter Transformer 테스트

검증 대상:
- disagreement_score 에지케이스 (1개/2개/N개 에이전트)
- bull/bear 비대칭 처리
- 빈 signals 처리
"""
import sys
import os

# Flask 의존성 로드를 피하기 위해 services 디렉터리를 직접 참조
_backend_dir = os.path.join(os.path.dirname(__file__), '..')
_services_dir = os.path.join(_backend_dir, 'app', 'services')
sys.path.insert(0, _services_dir)

from financial_adapter.transformer import (
    transform, _extract_red_flags, _build_audit_trace,
    _aggregate_bull_case
)


def _make_signals(agents_data):
    """테스트용 analyst_signals 구조 생성 헬퍼"""
    return agents_data


class TestExtractRedFlags:
    def test_single_agent_score_zero(self):
        """에이전트 1개 → disagreement_score=0.0"""
        signals = {
            "agent1": {"AAPL": {"signal": "bearish", "confidence": 80, "reasoning": "Overvalued"}}
        }
        flags = _extract_red_flags(signals, ["AAPL"])
        assert len(flags) == 1
        assert flags[0].agent_disagreement_score == 0.0
        assert flags[0].disagreement_sample_size == 1

    def test_two_agents_with_same_confidence(self):
        """에이전트 2개, 동일 confidence → score=0.0"""
        signals = {
            "agent1": {"AAPL": {"signal": "bearish", "confidence": 70, "reasoning": "A"}},
            "agent2": {"AAPL": {"signal": "bearish", "confidence": 70, "reasoning": "B"}},
        }
        flags = _extract_red_flags(signals, ["AAPL"])
        assert len(flags) == 1
        assert flags[0].agent_disagreement_score == 0.0

    def test_no_bearish_no_flags(self):
        """bearish 신호 없으면 RedFlag 없음"""
        signals = {
            "agent1": {"AAPL": {"signal": "bullish", "confidence": 90, "reasoning": "Growth"}},
        }
        flags = _extract_red_flags(signals, ["AAPL"])
        assert len(flags) == 0

    def test_trigger_condition_truncated(self):
        """trigger_condition은 200자로 절단"""
        signals = {
            "agent1": {"AAPL": {"signal": "bearish", "confidence": 80, "reasoning": "x" * 500}},
        }
        flags = _extract_red_flags(signals, ["AAPL"])
        assert len(flags[0].trigger_condition) <= 200

    def test_multiple_tickers(self):
        """여러 ticker에 대해 각각 RedFlag 생성"""
        signals = {
            "agent1": {
                "AAPL": {"signal": "bearish", "confidence": 70, "reasoning": "A"},
                "MSFT": {"signal": "bearish", "confidence": 60, "reasoning": "B"},
            },
        }
        flags = _extract_red_flags(signals, ["AAPL", "MSFT"])
        assert len(flags) == 2
        tickers = {f.signal_indicator for f in flags}
        assert tickers == {"AAPL", "MSFT"}


class TestBuildAuditTrace:
    def test_conflict_detection(self):
        """서로 다른 신호를 보내면 conflict_point=True"""
        signals = {
            "agent1": {"AAPL": {"signal": "bullish", "confidence": 80, "reasoning": "A"}},
            "agent2": {"AAPL": {"signal": "bearish", "confidence": 70, "reasoning": "B"}},
        }
        steps = _build_audit_trace(signals, ["AAPL"])
        conflict_steps = [s for s in steps if s.conflict_point]
        assert len(conflict_steps) >= 1

    def test_no_conflict_same_signal(self):
        """같은 신호이면 conflict 없음"""
        signals = {
            "agent1": {"AAPL": {"signal": "bullish", "confidence": 80, "reasoning": "A"}},
            "agent2": {"AAPL": {"signal": "bullish", "confidence": 90, "reasoning": "B"}},
        }
        steps = _build_audit_trace(signals, ["AAPL"])
        # 모든 에이전트가 같은 신호 → conflict 없어야 함
        conflict_steps = [s for s in steps if s.conflict_point]
        assert len(conflict_steps) == 0

    def test_agent_id_preserved(self):
        """agent_id가 AuditStep에 보존"""
        signals = {
            "warren_buffett": {"AAPL": {"signal": "bullish", "confidence": 80, "reasoning": "A"}},
        }
        steps = _build_audit_trace(signals, ["AAPL"])
        assert steps[0].agent_id == "warren_buffett"


class TestAggregateBullCase:
    def test_no_bullish_returns_empty(self):
        """bullish 신호 없으면 빈 문자열 반환 (억지 균형 금지)"""
        signals = {
            "agent1": {"AAPL": {"signal": "bearish", "confidence": 80, "reasoning": "Down"}},
        }
        result = _aggregate_bull_case(signals, ["AAPL"])
        assert result == ""

    def test_bullish_reasoning_collected(self):
        """bullish 신호의 reasoning이 수집되어야 한다"""
        signals = {
            "agent1": {"AAPL": {"signal": "bullish", "confidence": 90, "reasoning": "Strong growth"}},
            "agent2": {"AAPL": {"signal": "bullish", "confidence": 85, "reasoning": "Undervalued"}},
        }
        result = _aggregate_bull_case(signals, ["AAPL"])
        assert "Strong growth" in result or "Undervalued" in result


class TestTransformFull:
    def test_basic_transform(self):
        """기본 변환이 WorkbenchReport를 생성해야 한다"""
        raw = {
            "analyst_signals": {
                "warren_buffett": {
                    "AAPL": {"signal": "bullish", "confidence": 85, "reasoning": "Strong moat"},
                },
                "michael_burry": {
                    "AAPL": {"signal": "bearish", "confidence": 75, "reasoning": "Overpriced"},
                },
            },
            "decisions": {"AAPL": {"action": "hold"}},
        }
        report = transform(raw, ["AAPL"], [])
        assert report.event_summary != ""
        assert len(report.analysts_used) == 2
        assert report.tickers == ["AAPL"]
        assert report.top_conflict_points == []  # builder가 채움
        assert report.generated_at != ""

    def test_empty_signals(self):
        """빈 signals도 에러 없이 처리"""
        raw = {"analyst_signals": {}, "decisions": {}}
        report = transform(raw, ["AAPL"], [])
        assert report.event_summary != ""
        assert report.red_flags == []

    def test_document_snippets_license_unknown(self):
        """document_snippets는 license_status=unknown으로 초기화"""
        raw = {"analyst_signals": {}, "decisions": {}}
        snippets = [
            {"source_uri": "https://example.com", "snippet": "Data", "freshness": "2026-03-15"},
        ]
        report = transform(raw, [], snippets)
        assert len(report.evidence_graph) == 1
        assert report.evidence_graph[0].license_status == "unknown"
