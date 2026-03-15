"""
transformer.py — ai-hedge-fund raw output -> WorkbenchReport dataclass

Transforms the dict returned by run_hedge_fund() into a WorkbenchReport.
top_conflict_points is intentionally left empty ([]) here; it is filled later
by workbench_report_builder.py.
"""

import statistics
from datetime import datetime, timezone

from .schema import (
    WorkbenchReport, RedFlag, EvidenceItem, AuditStep
)


def transform(
    raw: dict,
    tickers: list[str],
    document_snippets: list[dict],  # [{source_uri, snippet, freshness}]
) -> WorkbenchReport:
    """
    Convert run_hedge_fund() output into a WorkbenchReport.

    Args:
        raw: dict with keys "analyst_signals" and "decisions"
        tickers: list of ticker symbols analyzed
        document_snippets: list of dicts with keys source_uri, snippet, freshness
    Returns:
        WorkbenchReport (top_conflict_points left empty for builder)
    """
    signals: dict = raw.get("analyst_signals", {})
    decisions: dict = raw.get("decisions", {})

    red_flags = _extract_red_flags(signals, tickers)
    audit_trace = _build_audit_trace(signals, tickers)
    event_summary = _build_event_summary(tickers, signals, decisions)
    bull_case = _aggregate_bull_case(signals, tickers)
    user_summary = _summarize_for_user(signals, decisions)
    evidence_graph = _build_evidence_graph(document_snippets)

    analysts_used = list(signals.keys())

    return WorkbenchReport(
        event_summary=event_summary,
        bull_case=bull_case,
        red_flags=red_flags,
        evidence_graph=evidence_graph,
        top_conflict_points=[],  # filled later by workbench_report_builder.py
        user_visible_summary=user_summary,
        internal_audit_trace=audit_trace,
        confidentiality_mode="stateless_cloud",
        audience_scope="non_personalized",
        tickers=list(tickers),
        analysts_used=analysts_used,
        generated_at=datetime.now(timezone.utc).isoformat(),
    )


# ---------------------------------------------------------------------------
# Private helpers
# ---------------------------------------------------------------------------

def _extract_red_flags(signals: dict, tickers: list[str]) -> list[RedFlag]:
    """
    For each ticker, find agents that gave a 'bearish' signal.
    Creates one RedFlag per ticker that has at least one bearish analyst.
    """
    red_flags: list[RedFlag] = []

    for ticker in tickers:
        bearish_agents: list[tuple[str, dict]] = []
        all_confidences: list[float] = []

        for agent_id, ticker_map in signals.items():
            if not isinstance(ticker_map, dict):
                continue
            ticker_data = ticker_map.get(ticker)
            if not isinstance(ticker_data, dict):
                continue

            confidence = float(ticker_data.get("confidence", 0.0))
            all_confidences.append(confidence)
            signal_val = ticker_data.get("signal", "").lower()
            if signal_val == "bearish":
                bearish_agents.append((agent_id, ticker_data))

        if not bearish_agents:
            continue

        total_agents = len(all_confidences)
        bearish_count = len(bearish_agents)

        if len(all_confidences) > 1:
            disagreement_score = statistics.stdev(all_confidences) / 100.0
        else:
            disagreement_score = 0.0

        # Use first bearish agent's reasoning as trigger_condition
        first_bearish_reasoning: str = bearish_agents[0][1].get("reasoning", "")
        trigger_condition = first_bearish_reasoning[:200]

        red_flags.append(RedFlag(
            trigger_condition=trigger_condition,
            signal_indicator=ticker,
            impact=f"Bearish consensus: {bearish_count}/{total_agents} analysts",
            agent_disagreement_score=disagreement_score,
            disagreement_sample_size=total_agents,
        ))

    return red_flags


def _build_audit_trace(signals: dict, tickers: list[str]) -> list[AuditStep]:
    """
    For each (agent_id, ticker) pair, create one AuditStep.
    conflict_point is True when this agent's signal differs from any other
    agent's signal for the same ticker.
    """
    # Pre-compute per-ticker signal sets for conflict detection
    ticker_signal_sets: dict[str, set[str]] = {}
    for ticker in tickers:
        seen: set[str] = set()
        for agent_id, ticker_map in signals.items():
            if not isinstance(ticker_map, dict):
                continue
            ticker_data = ticker_map.get(ticker)
            if not isinstance(ticker_data, dict):
                continue
            sig = ticker_data.get("signal", "").lower()
            if sig:
                seen.add(sig)
        ticker_signal_sets[ticker] = seen

    audit_steps: list[AuditStep] = []
    step_counter = 1

    for agent_id, ticker_map in signals.items():
        if not isinstance(ticker_map, dict):
            continue
        for ticker in tickers:
            ticker_data = ticker_map.get(ticker)
            if not isinstance(ticker_data, dict):
                continue

            signal_val = ticker_data.get("signal", "unknown")
            confidence = ticker_data.get("confidence", 0.0)

            # conflict if more than one distinct signal exists for this ticker
            conflict_point = len(ticker_signal_sets.get(ticker, set())) > 1

            summary = f"[{agent_id}] {ticker}: {signal_val} ({confidence}%)"

            audit_steps.append(AuditStep(
                step=step_counter,
                conflict_point=conflict_point,
                summary=summary,
                agent_id=agent_id,
            ))
            step_counter += 1

    return audit_steps


def _build_event_summary(
    tickers: list[str],
    signals: dict,
    decisions: dict,
) -> str:
    """Build a concise event summary string."""
    ticker_str = ", ".join(tickers) if tickers else "no tickers"
    analyst_count = len(signals)
    return f"Analysis of {ticker_str} using {analyst_count} analysts"


def _aggregate_bull_case(signals: dict, tickers: list[str]) -> str:
    """
    Collect all bullish signals' reasoning across tickers.
    Returns empty string if no bullish signals exist (no forced balance).
    """
    bullish_reasons: list[str] = []

    for agent_id, ticker_map in signals.items():
        if not isinstance(ticker_map, dict):
            continue
        for ticker in tickers:
            ticker_data = ticker_map.get(ticker)
            if not isinstance(ticker_data, dict):
                continue
            if ticker_data.get("signal", "").lower() == "bullish":
                reasoning = ticker_data.get("reasoning", "").strip()
                if reasoning:
                    bullish_reasons.append(f"[{agent_id}/{ticker}] {reasoning}")

    return " | ".join(bullish_reasons)


def _summarize_for_user(signals: dict, decisions: dict) -> str:
    """Create a user-friendly overall analysis summary."""
    if not signals:
        return "No analyst signals available."

    # Count signals across all agents and tickers
    counts: dict[str, int] = {"bullish": 0, "bearish": 0, "neutral": 0}
    for agent_id, ticker_map in signals.items():
        if not isinstance(ticker_map, dict):
            continue
        for ticker, ticker_data in ticker_map.items():
            if not isinstance(ticker_data, dict):
                continue
            sig = ticker_data.get("signal", "").lower()
            if sig in counts:
                counts[sig] += 1

    total = sum(counts.values())
    if total == 0:
        return "Insufficient data to generate a summary."

    dominant = max(counts, key=lambda k: counts[k])
    dominant_pct = round(counts[dominant] / total * 100)

    decision_summary = ""
    if decisions:
        actions = []
        for ticker, decision in decisions.items():
            if isinstance(decision, dict):
                action = decision.get("action", "")
                qty = decision.get("quantity", "")
                if action:
                    actions.append(f"{ticker}: {action}" + (f" x{qty}" if qty else ""))
        if actions:
            decision_summary = " Recommended actions: " + ", ".join(actions) + "."

    return (
        f"Overall sentiment is {dominant} ({dominant_pct}% of signals). "
        f"Bullish: {counts['bullish']}, Bearish: {counts['bearish']}, "
        f"Neutral: {counts['neutral']}."
        f"{decision_summary}"
    )


def _build_evidence_graph(document_snippets: list[dict]) -> list[EvidenceItem]:
    """Build EvidenceItem list from document snippets. license_status is 'unknown' initially."""
    items: list[EvidenceItem] = []
    for doc in document_snippets:
        if not isinstance(doc, dict):
            continue
        items.append(EvidenceItem(
            source_uri=doc.get("source_uri", ""),
            snippet=doc.get("snippet", ""),
            freshness=doc.get("freshness", ""),
            license_status="unknown",
            summary_link="",
        ))
    return items
