"""
Workbench Report Builder 테스트

검증 대상:
- build_top_conflict_points 3-tier fallback 알고리즘
- audit_conflict 우선, red_flag_fallback 보완, empty 최종
"""
import sys
import os

# Flask 의존성 로드를 피하기 위해 services 디렉터리를 직접 참조
_backend_dir = os.path.join(os.path.dirname(__file__), '..')
_services_dir = os.path.join(_backend_dir, 'app', 'services')
sys.path.insert(0, _services_dir)
sys.path.insert(0, _backend_dir)

from financial_adapter.schema import (
    AuditStep, RedFlag, ConflictPoint
)

# workbench_report_builder는 상대 임포트를 쓰므로 직접 임포트
import importlib.util
_builder_path = os.path.join(_services_dir, 'workbench_report_builder.py')
_spec = importlib.util.spec_from_file_location("workbench_report_builder", _builder_path)
_module = importlib.util.module_from_spec(_spec)

# 모듈이 사용하는 임포트를 패치
sys.modules['backend.app.services.financial_adapter.schema'] = sys.modules['financial_adapter.schema']
_spec.loader.exec_module(_module)
build_top_conflict_points = _module.build_top_conflict_points


class TestBuildTopConflictPoints:
    def test_tier1_audit_conflicts_fill_first(self):
        """conflict_point=True인 audit steps가 우선 채워진다"""
        trace = [
            AuditStep(step=1, conflict_point=True, summary="Conflict A", agent_id="a1"),
            AuditStep(step=2, conflict_point=False, summary="No conflict", agent_id="a2"),
            AuditStep(step=3, conflict_point=True, summary="Conflict B", agent_id="a3"),
        ]
        result = build_top_conflict_points(trace, [])
        assert len(result) == 2
        assert all(cp.source_type == "audit_conflict" for cp in result)

    def test_tier1_capped_at_max_count(self):
        """max_count 이상은 채워지지 않는다"""
        trace = [
            AuditStep(step=i, conflict_point=True, summary=f"C{i}", agent_id=f"a{i}")
            for i in range(5)
        ]
        result = build_top_conflict_points(trace, [], max_count=3)
        assert len(result) == 3

    def test_tier2_fallback_fills_remaining(self):
        """audit conflict가 부족하면 red_flag에서 보완"""
        trace = [
            AuditStep(step=1, conflict_point=True, summary="Conflict A", agent_id="a1"),
        ]
        flags = [
            RedFlag(
                trigger_condition="Bearish signal",
                signal_indicator="AAPL",
                impact="2/5 analysts",
                agent_disagreement_score=0.8,
                disagreement_sample_size=5,
            ),
            RedFlag(
                trigger_condition="Low confidence",
                signal_indicator="MSFT",
                impact="1/5 analysts",
                agent_disagreement_score=0.3,
                disagreement_sample_size=5,
            ),
        ]
        result = build_top_conflict_points(trace, flags, max_count=3)
        assert len(result) == 3
        assert result[0].source_type == "audit_conflict"
        assert result[1].source_type == "red_flag_fallback"
        assert result[1].topic == "AAPL"  # 높은 score가 먼저
        assert result[2].source_type == "red_flag_fallback"
        assert result[2].topic == "MSFT"

    def test_tier3_empty_when_no_data(self):
        """audit도 red_flag도 없으면 empty 상태 명시"""
        result = build_top_conflict_points([], [])
        assert len(result) == 1
        assert result[0].source_type == "empty"
        assert result[0].empty_reason is not None

    def test_no_empty_when_partial_data(self):
        """데이터가 일부라도 있으면 empty가 추가되지 않는다"""
        flags = [
            RedFlag(
                trigger_condition="Test",
                signal_indicator="AAPL",
                impact="Test",
                agent_disagreement_score=0.5,
                disagreement_sample_size=3,
            ),
        ]
        result = build_top_conflict_points([], flags, max_count=3)
        assert len(result) == 1
        assert result[0].source_type == "red_flag_fallback"
        # empty가 추가되지 않아야 함
        assert all(cp.source_type != "empty" for cp in result)

    def test_fallback_sorted_by_disagreement_desc(self):
        """fallback은 disagreement_score 내림차순으로 정렬"""
        flags = [
            RedFlag(trigger_condition="Low", signal_indicator="A", impact="", agent_disagreement_score=0.1),
            RedFlag(trigger_condition="High", signal_indicator="B", impact="", agent_disagreement_score=0.9),
            RedFlag(trigger_condition="Mid", signal_indicator="C", impact="", agent_disagreement_score=0.5),
        ]
        result = build_top_conflict_points([], flags, max_count=3)
        assert result[0].topic == "B"   # 0.9
        assert result[1].topic == "C"   # 0.5
        assert result[2].topic == "A"   # 0.1
