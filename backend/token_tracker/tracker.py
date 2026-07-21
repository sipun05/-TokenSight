"""
TokenTracker — Core token usage tracking engine.

Records every LLM call, computes costs, compares against reference models
to show how many tokens/dollars were saved, and surfaces model recommendations.
"""

from __future__ import annotations

import logging
import time
import uuid
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from .models_registry import (
    MODEL_REGISTRY,
    calculate_cost,
    get_cheaper_alternatives,
    get_model_info,
    get_recommended_model_for_task,
)

logger = logging.getLogger(__name__)


class TokenUsageRecord:
    """Single LLM call record."""

    def __init__(
        self,
        session_id: str,
        agent_name: str,
        task_type: str,
        model_used: str,
        input_tokens: int,
        output_tokens: int,
        duration_ms: float,
        cached: bool = False,
    ):
        self.id = str(uuid.uuid4())
        self.session_id = session_id
        self.agent_name = agent_name
        self.task_type = task_type
        self.model_used = model_used
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.total_tokens = input_tokens + output_tokens
        self.duration_ms = duration_ms
        self.cached = cached
        self.timestamp = datetime.utcnow()

        # Cost with the actual model
        self.actual_cost_usd = calculate_cost(model_used, input_tokens, output_tokens)

        # Cost if the user had used gpt-4-turbo (expensive baseline for savings calc)
        self.baseline_cost_usd = calculate_cost("gpt-4-turbo", input_tokens, output_tokens)

        # Savings vs baseline
        self.saved_usd = max(0.0, self.baseline_cost_usd - self.actual_cost_usd)

        model_info = get_model_info(model_used)
        self.model_display_name = model_info["display_name"] if model_info else model_used
        self.provider = model_info["provider"] if model_info else "unknown"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "session_id": self.session_id,
            "agent_name": self.agent_name,
            "task_type": self.task_type,
            "model_used": self.model_used,
            "model_display_name": self.model_display_name,
            "provider": self.provider,
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "total_tokens": self.total_tokens,
            "duration_ms": round(self.duration_ms, 2),
            "cached": self.cached,
            "actual_cost_usd": self.actual_cost_usd,
            "baseline_cost_usd": self.baseline_cost_usd,
            "saved_usd": self.saved_usd,
            "timestamp": self.timestamp.isoformat(),
        }


class TokenTracker:
    """
    Singleton token usage tracker.

    - Records every LLM call via `record_usage()`
    - Provides aggregate stats per session, per agent, per model
    - Computes token savings vs expensive baseline
    - Recommends cheaper models for each task type
    """

    _instance: Optional["TokenTracker"] = None

    def __new__(cls) -> "TokenTracker":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        # All records in memory (for now; can be persisted to DB)
        self._records: List[TokenUsageRecord] = []
        # Running totals
        self._session_totals: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {
                "total_input_tokens": 0,
                "total_output_tokens": 0,
                "total_tokens": 0,
                "total_cost_usd": 0.0,
                "total_saved_usd": 0.0,
                "call_count": 0,
                "agents_used": set(),
                "models_used": set(),
                "started_at": None,
            }
        )

    # ──────────────────────────────────────────────────────────────────────────
    # Core recording
    # ──────────────────────────────────────────────────────────────────────────

    def record_usage(
        self,
        session_id: str,
        agent_name: str,
        task_type: str,
        model_used: str,
        input_tokens: int,
        output_tokens: int,
        duration_ms: float = 0.0,
        cached: bool = False,
    ) -> TokenUsageRecord:
        """Record one LLM call and return the created record."""
        record = TokenUsageRecord(
            session_id=session_id,
            agent_name=agent_name,
            task_type=task_type,
            model_used=model_used,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            duration_ms=duration_ms,
            cached=cached,
        )
        self._records.append(record)

        # Update running totals
        s = self._session_totals[session_id]
        if s["started_at"] is None:
            s["started_at"] = record.timestamp
        s["total_input_tokens"] += input_tokens
        s["total_output_tokens"] += output_tokens
        s["total_tokens"] += record.total_tokens
        s["total_cost_usd"] += record.actual_cost_usd
        s["total_saved_usd"] += record.saved_usd
        s["call_count"] += 1
        s["agents_used"].add(agent_name)
        s["models_used"].add(model_used)

        logger.info(
            f"[TokenTracker] {agent_name} | {model_used} | "
            f"in={input_tokens} out={output_tokens} | "
            f"cost=${record.actual_cost_usd:.6f} | saved=${record.saved_usd:.6f}"
        )
        return record

    # ──────────────────────────────────────────────────────────────────────────
    # Session analytics
    # ──────────────────────────────────────────────────────────────────────────

    def get_session_summary(self, session_id: str) -> Dict[str, Any]:
        """Full analytics for one workflow run."""
        s = self._session_totals.get(session_id, {})
        records = [r for r in self._records if r.session_id == session_id]

        # Per-agent breakdown
        agent_breakdown: Dict[str, Dict] = defaultdict(
            lambda: {
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
                "cost_usd": 0.0,
                "saved_usd": 0.0,
                "calls": 0,
                "models": set(),
            }
        )
        # Per-model breakdown
        model_breakdown: Dict[str, Dict] = defaultdict(
            lambda: {
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
                "cost_usd": 0.0,
                "calls": 0,
            }
        )
        for r in records:
            ab = agent_breakdown[r.agent_name]
            ab["input_tokens"] += r.input_tokens
            ab["output_tokens"] += r.output_tokens
            ab["total_tokens"] += r.total_tokens
            ab["cost_usd"] += r.actual_cost_usd
            ab["saved_usd"] += r.saved_usd
            ab["calls"] += 1
            ab["models"].add(r.model_used)

            mb = model_breakdown[r.model_used]
            mb["input_tokens"] += r.input_tokens
            mb["output_tokens"] += r.output_tokens
            mb["total_tokens"] += r.total_tokens
            mb["cost_usd"] += r.actual_cost_usd
            mb["calls"] += 1

        # Serialize sets to lists
        for ab in agent_breakdown.values():
            ab["models"] = list(ab["models"])
        for model_id, mb in model_breakdown.items():
            info = get_model_info(model_id)
            mb["display_name"] = info["display_name"] if info else model_id
            mb["provider"] = info["provider"] if info else "unknown"
            mb["tier"] = info["tier"] if info else "unknown"

        total_tokens = s.get("total_tokens", 0)
        total_cost = s.get("total_cost_usd", 0.0)
        total_saved = s.get("total_saved_usd", 0.0)
        baseline_cost = total_cost + total_saved

        return {
            "session_id": session_id,
            "summary": {
                "total_input_tokens": s.get("total_input_tokens", 0),
                "total_output_tokens": s.get("total_output_tokens", 0),
                "total_tokens": total_tokens,
                "total_cost_usd": round(total_cost, 6),
                "baseline_cost_usd": round(baseline_cost, 6),
                "total_saved_usd": round(total_saved, 6),
                "savings_percentage": (
                    round((total_saved / baseline_cost) * 100, 1)
                    if baseline_cost > 0
                    else 0.0
                ),
                "call_count": s.get("call_count", 0),
                "agents_used": list(s.get("agents_used", set())),
                "models_used": list(s.get("models_used", set())),
            },
            "agent_breakdown": dict(agent_breakdown),
            "model_breakdown": dict(model_breakdown),
            "records": [r.to_dict() for r in records],
        }

    def get_all_sessions_summary(self) -> Dict[str, Any]:
        """Aggregate stats across all sessions."""
        if not self._records:
            return self._empty_global_summary()

        total_tokens = sum(r.total_tokens for r in self._records)
        total_cost = sum(r.actual_cost_usd for r in self._records)
        total_saved = sum(r.saved_usd for r in self._records)
        baseline_cost = total_cost + total_saved

        # Token burn over time — group by hour
        hourly: Dict[str, Dict] = defaultdict(
            lambda: {"tokens": 0, "cost_usd": 0.0, "saved_usd": 0.0}
        )
        for r in self._records:
            hour_key = r.timestamp.strftime("%Y-%m-%dT%H:00")
            hourly[hour_key]["tokens"] += r.total_tokens
            hourly[hour_key]["cost_usd"] += r.actual_cost_usd
            hourly[hour_key]["saved_usd"] += r.saved_usd

        # Per-model usage
        model_usage: Dict[str, Dict] = defaultdict(
            lambda: {"tokens": 0, "cost_usd": 0.0, "calls": 0}
        )
        for r in self._records:
            model_usage[r.model_used]["tokens"] += r.total_tokens
            model_usage[r.model_used]["cost_usd"] += r.actual_cost_usd
            model_usage[r.model_used]["calls"] += 1

        # Add display info
        model_usage_list = []
        for model_id, data in model_usage.items():
            info = get_model_info(model_id)
            model_usage_list.append(
                {
                    "model_id": model_id,
                    "display_name": info["display_name"] if info else model_id,
                    "provider": info["provider"] if info else "unknown",
                    "tier": info["tier"] if info else "unknown",
                    "tokens": data["tokens"],
                    "cost_usd": round(data["cost_usd"], 6),
                    "calls": data["calls"],
                    "percentage_of_total_tokens": (
                        round((data["tokens"] / total_tokens) * 100, 1)
                        if total_tokens > 0
                        else 0
                    ),
                }
            )
        model_usage_list.sort(key=lambda x: x["tokens"], reverse=True)

        return {
            "total_sessions": len(self._session_totals),
            "total_calls": len(self._records),
            "total_tokens": total_tokens,
            "total_cost_usd": round(total_cost, 6),
            "baseline_cost_usd": round(baseline_cost, 6),
            "total_saved_usd": round(total_saved, 6),
            "savings_percentage": (
                round((total_saved / baseline_cost) * 100, 1) if baseline_cost > 0 else 0.0
            ),
            "hourly_burn": [
                {"hour": k, **v} for k, v in sorted(hourly.items())
            ],
            "model_usage": model_usage_list,
        }

    def get_recommendations(self, session_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Analyse which models were used for each task type in the session
        and recommend cheaper alternatives with projected savings.
        """
        records = (
            [r for r in self._records if r.session_id == session_id]
            if session_id
            else self._records
        )
        if not records:
            return []

        # Group by task_type → model actually used
        task_model_usage: Dict[str, Dict] = defaultdict(
            lambda: {"tokens": 0, "cost_usd": 0.0, "calls": 0, "model_ids": set()}
        )
        for r in records:
            t = task_model_usage[r.task_type]
            t["tokens"] += r.total_tokens
            t["cost_usd"] += r.actual_cost_usd
            t["calls"] += 1
            t["model_ids"].add(r.model_used)

        recommendations = []
        for task_type, usage in task_model_usage.items():
            # Use the most expensive model they chose for this task
            most_expensive_model = max(
                usage["model_ids"],
                key=lambda m: (
                    MODEL_REGISTRY.get(m, {}).get("input_cost_per_1m", 0)
                    + MODEL_REGISTRY.get(m, {}).get("output_cost_per_1m", 0)
                ),
            )
            alternatives = get_cheaper_alternatives(most_expensive_model, task_type)
            if not alternatives:
                continue

            best = alternatives[0]
            # Project savings on actual token volume
            projected_saving = (usage["tokens"] / 1_000_000) * best["savings_per_1m_tokens"]

            recommendations.append(
                {
                    "task_type": task_type,
                    "current_model": most_expensive_model,
                    "current_model_name": get_model_info(most_expensive_model)["display_name"]
                    if get_model_info(most_expensive_model)
                    else most_expensive_model,
                    "tokens_used": usage["tokens"],
                    "actual_cost_usd": round(usage["cost_usd"], 6),
                    "calls": usage["calls"],
                    "top_alternative": best,
                    "projected_savings_usd": round(projected_saving, 6),
                    "projected_savings_pct": best["savings_percentage"],
                    "all_alternatives": alternatives,
                }
            )

        recommendations.sort(key=lambda x: x["projected_savings_usd"], reverse=True)
        return recommendations

    # ──────────────────────────────────────────────────────────────────────────
    # Helpers
    # ──────────────────────────────────────────────────────────────────────────

    def _empty_global_summary(self) -> Dict[str, Any]:
        return {
            "total_sessions": 0,
            "total_calls": 0,
            "total_tokens": 0,
            "total_cost_usd": 0.0,
            "baseline_cost_usd": 0.0,
            "total_saved_usd": 0.0,
            "savings_percentage": 0.0,
            "hourly_burn": [],
            "model_usage": [],
        }

    def clear_session(self, session_id: str):
        """Remove all records for a session."""
        self._records = [r for r in self._records if r.session_id != session_id]
        self._session_totals.pop(session_id, None)

    def reset(self):
        """Full reset — for testing."""
        self._records.clear()
        self._session_totals.clear()


# Global singleton
token_tracker = TokenTracker()
