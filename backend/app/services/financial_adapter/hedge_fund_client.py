"""
AI Hedge Fund subprocess client.

Runs ai-hedge-fund/run_for_mirofish.py inside ai-hedge-fund's own venv as an
isolated subprocess so its dependencies never conflict with MiroFish's venv.

Required environment variables:
    AI_HEDGE_FUND_PYTHON  - absolute path to the ai-hedge-fund venv Python binary
                            e.g. /Users/you/IdeaProjects/MiroFish/ai-hedge-fund/.venv/bin/python
    AI_HEDGE_FUND_DIR     - absolute path to the ai-hedge-fund project root
                            e.g. /Users/you/IdeaProjects/MiroFish/ai-hedge-fund
"""

import json
import logging
import os
import subprocess
import tempfile

logger = logging.getLogger("mirofish.financial_adapter.hedge_fund_client")

# Perspective -> analyst list presets.
# Empty list means "all analysts" (ai-hedge-fund default behaviour).
_PERSPECTIVE_ANALYSTS = {
    "bullish": [
        "cathie_wood",
        "peter_lynch",
        "growth_analyst",
        "warren_buffett",
        "phil_fisher",
        "rakesh_jhunjhunwala",
    ],
    "bearish": [
        "michael_burry",
        "ben_graham",
        "fundamentals_analyst",
        "technical_analyst",
        "news_sentiment_analyst",
        "aswath_damodaran",
    ],
    "contrarian": [],  # empty = all analysts
}


def get_analysts_for_perspective(perspective: str) -> list:
    """
    Return the analyst list for the given perspective preset.

    Args:
        perspective: One of "bullish", "bearish", "contrarian".

    Returns:
        List of analyst key strings. Empty list means all analysts.
    """
    return _PERSPECTIVE_ANALYSTS.get(perspective, [])


def run_hedge_fund_isolated(
    tickers: list,
    selected_analysts: list,
    start_date: str,
    end_date: str,
) -> dict:
    """
    Run ai-hedge-fund in an isolated subprocess using its own venv Python.

    Args:
        tickers:           List of ticker symbols, e.g. ["AAPL", "TSLA"].
        selected_analysts: List of analyst keys. Empty list = all analysts.
        start_date:        Analysis start date string, e.g. "2024-01-01".
        end_date:          Analysis end date string, e.g. "2024-03-31".

    Returns:
        Parsed dict with keys "decisions" and "analyst_signals".

    Raises:
        RuntimeError: If the subprocess fails or returns invalid JSON.
    """
    python_bin = os.environ.get("AI_HEDGE_FUND_PYTHON")
    hedge_fund_dir = os.environ.get("AI_HEDGE_FUND_DIR")

    if not python_bin:
        raise RuntimeError(
            "AI_HEDGE_FUND_PYTHON environment variable is not set. "
            "Set it to the absolute path of the ai-hedge-fund venv Python binary."
        )
    if not hedge_fund_dir:
        raise RuntimeError(
            "AI_HEDGE_FUND_DIR environment variable is not set. "
            "Set it to the absolute path of the ai-hedge-fund project root."
        )

    wrapper_script = os.path.join(hedge_fund_dir, "run_for_mirofish.py")

    payload = {
        "tickers": tickers,
        "start_date": start_date,
        "end_date": end_date,
        "portfolio": {},
        "show_reasoning": False,
        "selected_analysts": selected_analysts,
        "model_name": os.environ.get("AI_HEDGE_FUND_MODEL_NAME", "gpt-4o-mini"),
        "model_provider": os.environ.get("AI_HEDGE_FUND_MODEL_PROVIDER", "OpenAI"),
    }

    tmp_file = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False,
            encoding="utf-8",
        ) as f:
            json.dump(payload, f, ensure_ascii=False)
            tmp_file = f.name

        logger.info(
            "Running ai-hedge-fund subprocess: tickers=%s analysts=%s dates=%s~%s",
            tickers,
            selected_analysts or "all",
            start_date,
            end_date,
        )

        proc = subprocess.run(
            [python_bin, wrapper_script, tmp_file],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=300,
            cwd=hedge_fund_dir,
        )

        if proc.returncode != 0:
            stderr_text = proc.stderr.decode("utf-8", errors="replace")
            logger.error(
                "ai-hedge-fund subprocess failed (exit %d):\n%s",
                proc.returncode,
                stderr_text,
            )
            raise RuntimeError(
                f"ai-hedge-fund subprocess exited with code {proc.returncode}. "
                f"stderr: {stderr_text[:500]}"
            )

        stdout_text = proc.stdout.decode("utf-8", errors="replace").strip()

        try:
            result = json.loads(stdout_text)
        except json.JSONDecodeError as e:
            logger.error(
                "ai-hedge-fund returned invalid JSON: %s\nraw stdout: %s",
                e,
                stdout_text[:500],
            )
            raise RuntimeError(
                f"ai-hedge-fund returned invalid JSON: {e}. "
                f"raw output: {stdout_text[:200]}"
            )

        logger.info("ai-hedge-fund subprocess completed successfully.")
        return result

    finally:
        if tmp_file and os.path.exists(tmp_file):
            try:
                os.unlink(tmp_file)
            except OSError as e:
                logger.warning("Failed to delete temp payload file %s: %s", tmp_file, e)
