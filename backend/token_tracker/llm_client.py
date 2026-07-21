"""
LLM Client — Thin wrapper around OpenAI that auto-tracks token usage.

Usage:
    from token_tracker.llm_client import llm_call

    result = await llm_call(
        session_id="abc",
        agent_name="PlannerAgent",
        task_type="planning",
        messages=[{"role": "user", "content": "..."}],
        model="gpt-4o-mini",   # override per-call
    )
    # result["content"]       → LLM response text
    # result["token_record"]  → TokenUsageRecord
"""

from __future__ import annotations

import logging
import time
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

# Try importing OpenAI; fall back gracefully if not installed
try:
    from openai import AsyncOpenAI  # type: ignore
    _openai_available = True
except ImportError:
    _openai_available = False
    logger.warning("openai package not installed — using mock LLM responses")

from config import settings
from .tracker import token_tracker
from .models_registry import get_model_info

# Singleton async client
_client: Optional[Any] = None


def _get_client():
    global _client
    if _client is None and _openai_available and settings.OPENAI_API_KEY:
        _client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
    return _client


async def llm_call(
    session_id: str,
    agent_name: str,
    task_type: str,
    messages: List[Dict[str, str]],
    model: Optional[str] = None,
    temperature: float = 0.7,
    max_tokens: Optional[int] = None,
    system_prompt: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Make an LLM call with automatic token tracking.

    Returns:
        {
            "content": str,
            "model": str,
            "input_tokens": int,
            "output_tokens": int,
            "total_tokens": int,
            "cost_usd": float,
            "saved_usd": float,
            "duration_ms": float,
            "token_record": TokenUsageRecord,
        }
    """
    model = model or settings.OPENAI_MODEL or "gpt-4o-mini"

    # Build final messages list
    all_messages = []
    if system_prompt:
        all_messages.append({"role": "system", "content": system_prompt})
    all_messages.extend(messages)

    client = _get_client()
    start = time.perf_counter()

    if client is None or not _openai_available:
        # ── Mock path (no API key / no openai package) ──────────────────────
        logger.warning(f"[LLM Mock] {agent_name} | {model} — returning mock response")
        mock_content, mock_in, mock_out = _mock_response(task_type, messages)
        duration_ms = (time.perf_counter() - start) * 1000

        record = token_tracker.record_usage(
            session_id=session_id,
            agent_name=agent_name,
            task_type=task_type,
            model_used=model,
            input_tokens=mock_in,
            output_tokens=mock_out,
            duration_ms=duration_ms,
        )
        return {
            "content": mock_content,
            "model": model,
            "input_tokens": mock_in,
            "output_tokens": mock_out,
            "total_tokens": mock_in + mock_out,
            "cost_usd": record.actual_cost_usd,
            "saved_usd": record.saved_usd,
            "duration_ms": duration_ms,
            "token_record": record,
            "mock": True,
        }

    # ── Real OpenAI call ─────────────────────────────────────────────────────
    try:
        kwargs: Dict[str, Any] = {
            "model": model,
            "messages": all_messages,
            "temperature": temperature,
        }
        if max_tokens:
            kwargs["max_tokens"] = max_tokens

        response = await client.chat.completions.create(**kwargs)

        duration_ms = (time.perf_counter() - start) * 1000
        usage = response.usage
        content = response.choices[0].message.content or ""

        record = token_tracker.record_usage(
            session_id=session_id,
            agent_name=agent_name,
            task_type=task_type,
            model_used=model,
            input_tokens=usage.prompt_tokens,
            output_tokens=usage.completion_tokens,
            duration_ms=duration_ms,
        )

        return {
            "content": content,
            "model": model,
            "input_tokens": usage.prompt_tokens,
            "output_tokens": usage.completion_tokens,
            "total_tokens": usage.total_tokens,
            "cost_usd": record.actual_cost_usd,
            "saved_usd": record.saved_usd,
            "duration_ms": duration_ms,
            "token_record": record,
            "mock": False,
        }

    except Exception as e:
        duration_ms = (time.perf_counter() - start) * 1000
        logger.error(f"[LLM Error] {agent_name}: {e}")
        # Fall back to mock so the pipeline doesn't crash
        mock_content, mock_in, mock_out = _mock_response(task_type, messages)
        record = token_tracker.record_usage(
            session_id=session_id,
            agent_name=agent_name,
            task_type=task_type,
            model_used=model,
            input_tokens=mock_in,
            output_tokens=mock_out,
            duration_ms=duration_ms,
        )
        return {
            "content": mock_content,
            "model": model,
            "input_tokens": mock_in,
            "output_tokens": mock_out,
            "total_tokens": mock_in + mock_out,
            "cost_usd": record.actual_cost_usd,
            "saved_usd": record.saved_usd,
            "duration_ms": duration_ms,
            "token_record": record,
            "mock": True,
            "error": str(e),
        }


def _mock_response(task_type: str, messages: List[Dict]) -> tuple[str, int, int]:
    """Return realistic mock content and token counts for a given task type."""
    # Estimate input tokens from message length
    total_chars = sum(len(m.get("content", "")) for m in messages)
    mock_input_tokens = max(50, total_chars // 4)  # ~4 chars per token

    mock_outputs = {
        "planning": (
            '{"steps": ["1. Identify key entities", "2. Search recent data", '
            '"3. Retrieve historical context", "4. Perform trend analysis", '
            '"5. Generate SWOT", "6. Create recommendations", "7. Draft report"]}',
            180,
        ),
        "research": (
            "Found 5 relevant sources covering market dynamics, recent competitor moves, "
            "and regulatory developments. Key themes: AI adoption acceleration, cost pressure, "
            "new entrants from Big Tech.",
            220,
        ),
        "analysis": (
            '{"swot": {"strengths": ["Market leadership", "Strong R&D"], '
            '"weaknesses": ["High burn rate"], "opportunities": ["Emerging markets"], '
            '"threats": ["Big Tech competition"]}, '
            '"trends": ["AI-native products", "Consolidation wave"], '
            '"sentiment": "cautiously optimistic"}',
            350,
        ),
        "report_generation": (
            "# Executive Summary\n\nThis analysis covers competitive positioning, "
            "market trends, and strategic recommendations. Key finding: the company "
            "maintains a defensible moat but faces headwinds from commoditization.\n\n"
            "## Recommendations\n1. Double down on vertical AI\n2. Expand partnerships\n"
            "3. Reduce customer acquisition cost",
            480,
        ),
        "summarization": (
            "Summary: The document outlines three core themes — market expansion, "
            "technology differentiation, and operational efficiency. "
            "Priority action: accelerate product roadmap.",
            120,
        ),
        "memory": (
            '{"stored": true, "key": "context_snapshot", "summary": "Analysis complete"}',
            60,
        ),
    }

    content, mock_output_tokens = mock_outputs.get(task_type, ("Task completed successfully.", 100))
    return content, mock_input_tokens, mock_output_tokens
