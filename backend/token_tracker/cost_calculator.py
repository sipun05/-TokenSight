"""
CostCalculator — Utility for projecting costs and comparing model options.
"""

from typing import Dict, List, Any
from .models_registry import MODEL_REGISTRY, calculate_cost, get_model_info


class CostCalculator:
    """Project and compare LLM costs across models."""

    @staticmethod
    def compare_models(
        input_tokens: int,
        output_tokens: int,
        model_ids: List[str] = None,
    ) -> List[Dict[str, Any]]:
        """
        Compare the cost of running the same prompt across multiple models.
        Returns sorted list from cheapest to most expensive.
        """
        if model_ids is None:
            model_ids = list(MODEL_REGISTRY.keys())

        results = []
        for model_id in model_ids:
            info = get_model_info(model_id)
            if not info:
                continue
            cost = calculate_cost(model_id, input_tokens, output_tokens)
            results.append(
                {
                    "model_id": model_id,
                    "display_name": info["display_name"],
                    "provider": info["provider"],
                    "tier": info["tier"],
                    "quality": info["quality"],
                    "speed": info["speed"],
                    "cost_usd": cost,
                    "input_cost_per_1m": info["input_cost_per_1m"],
                    "output_cost_per_1m": info["output_cost_per_1m"],
                }
            )

        results.sort(key=lambda x: x["cost_usd"])

        # Add savings vs most expensive in the list
        if results:
            max_cost = results[-1]["cost_usd"]
            for r in results:
                r["savings_vs_most_expensive_usd"] = round(max_cost - r["cost_usd"], 8)
                r["savings_vs_most_expensive_pct"] = (
                    round(((max_cost - r["cost_usd"]) / max_cost) * 100, 1)
                    if max_cost > 0
                    else 0.0
                )
        return results

    @staticmethod
    def project_monthly_cost(
        daily_calls: int,
        avg_input_tokens: int,
        avg_output_tokens: int,
        model_id: str,
    ) -> Dict[str, Any]:
        """Project monthly cost based on usage patterns."""
        daily_cost = calculate_cost(model_id, avg_input_tokens, avg_output_tokens) * daily_calls
        monthly_cost = daily_cost * 30
        yearly_cost = daily_cost * 365

        info = get_model_info(model_id)
        return {
            "model_id": model_id,
            "display_name": info["display_name"] if info else model_id,
            "daily_calls": daily_calls,
            "avg_tokens_per_call": avg_input_tokens + avg_output_tokens,
            "daily_cost_usd": round(daily_cost, 4),
            "monthly_cost_usd": round(monthly_cost, 4),
            "yearly_cost_usd": round(yearly_cost, 4),
        }

    @staticmethod
    def token_budget_check(
        model_id: str,
        budget_usd: float,
        avg_input_tokens: int,
        avg_output_tokens: int,
    ) -> Dict[str, Any]:
        """
        Given a dollar budget, how many calls can you afford?
        """
        cost_per_call = calculate_cost(model_id, avg_input_tokens, avg_output_tokens)
        max_calls = int(budget_usd / cost_per_call) if cost_per_call > 0 else 0
        info = get_model_info(model_id)
        return {
            "model_id": model_id,
            "display_name": info["display_name"] if info else model_id,
            "budget_usd": budget_usd,
            "cost_per_call_usd": round(cost_per_call, 8),
            "max_calls_within_budget": max_calls,
        }
