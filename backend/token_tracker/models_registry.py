"""
Model Registry - Pricing, capabilities, and efficiency data for all major LLM models.
Prices are per 1 million tokens (input/output) in USD. Updated July 2025.
"""

from typing import Dict, Any, List, Optional

MODEL_REGISTRY: Dict[str, Dict[str, Any]] = {
    # ─── OpenAI ───────────────────────────────────────────────────────────────
    "gpt-4o": {
        "provider": "openai",
        "display_name": "GPT-4o",
        "context_window": 128_000,
        "input_cost_per_1m": 2.50,
        "output_cost_per_1m": 10.00,
        "cached_input_cost_per_1m": 1.25,
        "tier": "flagship",
        "speed": "fast",
        "quality": "excellent",
        "best_for": ["complex reasoning", "code", "multimodal", "long context"],
        "description": "Most capable OpenAI model. Great balance of speed and intelligence.",
    },
    "gpt-4o-mini": {
        "provider": "openai",
        "display_name": "GPT-4o Mini",
        "context_window": 128_000,
        "input_cost_per_1m": 0.15,
        "output_cost_per_1m": 0.60,
        "cached_input_cost_per_1m": 0.075,
        "tier": "efficient",
        "speed": "very fast",
        "quality": "good",
        "best_for": ["summarization", "classification", "simple Q&A", "data extraction"],
        "description": "Best price-performance for simple tasks. 16x cheaper than GPT-4o.",
    },
    "gpt-4-turbo": {
        "provider": "openai",
        "display_name": "GPT-4 Turbo",
        "context_window": 128_000,
        "input_cost_per_1m": 10.00,
        "output_cost_per_1m": 30.00,
        "cached_input_cost_per_1m": 5.00,
        "tier": "premium",
        "speed": "moderate",
        "quality": "excellent",
        "best_for": ["deep analysis", "legal", "medical", "nuanced writing"],
        "description": "Premium model for highly nuanced tasks.",
    },
    "gpt-3.5-turbo": {
        "provider": "openai",
        "display_name": "GPT-3.5 Turbo",
        "context_window": 16_385,
        "input_cost_per_1m": 0.50,
        "output_cost_per_1m": 1.50,
        "cached_input_cost_per_1m": 0.25,
        "tier": "budget",
        "speed": "very fast",
        "quality": "moderate",
        "best_for": ["chatbots", "simple drafting", "keyword extraction"],
        "description": "Budget-friendly for high-volume simple tasks.",
    },
    "o1": {
        "provider": "openai",
        "display_name": "o1",
        "context_window": 200_000,
        "input_cost_per_1m": 15.00,
        "output_cost_per_1m": 60.00,
        "cached_input_cost_per_1m": 7.50,
        "tier": "reasoning",
        "speed": "slow",
        "quality": "exceptional",
        "best_for": ["math", "science", "complex coding", "multi-step reasoning"],
        "description": "Reasoning model for the hardest problems. Use sparingly.",
    },
    "o3-mini": {
        "provider": "openai",
        "display_name": "o3-mini",
        "context_window": 200_000,
        "input_cost_per_1m": 1.10,
        "output_cost_per_1m": 4.40,
        "cached_input_cost_per_1m": 0.55,
        "tier": "reasoning-efficient",
        "speed": "fast",
        "quality": "very good",
        "best_for": ["coding", "math", "structured analysis"],
        "description": "Compact reasoning model. Great quality at fraction of o1 cost.",
    },

    # ─── Anthropic ────────────────────────────────────────────────────────────
    "claude-3-5-sonnet-20241022": {
        "provider": "anthropic",
        "display_name": "Claude 3.5 Sonnet",
        "context_window": 200_000,
        "input_cost_per_1m": 3.00,
        "output_cost_per_1m": 15.00,
        "cached_input_cost_per_1m": 0.30,
        "tier": "flagship",
        "speed": "fast",
        "quality": "excellent",
        "best_for": ["writing", "analysis", "coding", "long documents"],
        "description": "Anthropic's best model. Outstanding at nuanced writing and analysis.",
    },
    "claude-3-5-haiku-20241022": {
        "provider": "anthropic",
        "display_name": "Claude 3.5 Haiku",
        "context_window": 200_000,
        "input_cost_per_1m": 0.80,
        "output_cost_per_1m": 4.00,
        "cached_input_cost_per_1m": 0.08,
        "tier": "efficient",
        "speed": "very fast",
        "quality": "good",
        "best_for": ["summarization", "quick analysis", "classification"],
        "description": "Fast and cheap Claude model. Ideal for high-volume processing.",
    },
    "claude-3-opus-20240229": {
        "provider": "anthropic",
        "display_name": "Claude 3 Opus",
        "context_window": 200_000,
        "input_cost_per_1m": 15.00,
        "output_cost_per_1m": 75.00,
        "cached_input_cost_per_1m": 1.50,
        "tier": "premium",
        "speed": "slow",
        "quality": "exceptional",
        "best_for": ["research synthesis", "complex reports", "nuanced judgment"],
        "description": "Anthropic's most powerful model for complex, high-stakes tasks.",
    },

    # ─── Google ───────────────────────────────────────────────────────────────
    "gemini-1.5-pro": {
        "provider": "google",
        "display_name": "Gemini 1.5 Pro",
        "context_window": 2_000_000,
        "input_cost_per_1m": 3.50,
        "output_cost_per_1m": 10.50,
        "cached_input_cost_per_1m": 0.875,
        "tier": "flagship",
        "speed": "fast",
        "quality": "excellent",
        "best_for": ["very long documents", "multimodal", "video analysis"],
        "description": "Largest context window (2M tokens). Best for massive document sets.",
    },
    "gemini-1.5-flash": {
        "provider": "google",
        "display_name": "Gemini 1.5 Flash",
        "context_window": 1_000_000,
        "input_cost_per_1m": 0.075,
        "output_cost_per_1m": 0.30,
        "cached_input_cost_per_1m": 0.01875,
        "tier": "efficient",
        "speed": "very fast",
        "quality": "good",
        "best_for": ["high volume", "summarization", "extraction"],
        "description": "Cheapest capable model on the market. Great for bulk processing.",
    },
    "gemini-2.0-flash": {
        "provider": "google",
        "display_name": "Gemini 2.0 Flash",
        "context_window": 1_000_000,
        "input_cost_per_1m": 0.10,
        "output_cost_per_1m": 0.40,
        "cached_input_cost_per_1m": 0.025,
        "tier": "efficient",
        "speed": "very fast",
        "quality": "very good",
        "best_for": ["agentic tasks", "tool use", "multimodal"],
        "description": "Next-gen Flash model with agentic capabilities.",
    },

    # ─── Meta / Open Source ───────────────────────────────────────────────────
    "llama-3.3-70b": {
        "provider": "meta",
        "display_name": "Llama 3.3 70B",
        "context_window": 128_000,
        "input_cost_per_1m": 0.59,
        "output_cost_per_1m": 0.79,
        "cached_input_cost_per_1m": 0.295,
        "tier": "efficient",
        "speed": "fast",
        "quality": "very good",
        "best_for": ["general purpose", "instruction following", "budget-conscious"],
        "description": "Best open-source model. Near GPT-4 quality at fraction of cost.",
    },
    "llama-3.1-8b": {
        "provider": "meta",
        "display_name": "Llama 3.1 8B",
        "context_window": 128_000,
        "input_cost_per_1m": 0.04,
        "output_cost_per_1m": 0.04,
        "cached_input_cost_per_1m": 0.02,
        "tier": "budget",
        "speed": "very fast",
        "quality": "moderate",
        "best_for": ["simple tasks", "on-device inference", "cost minimization"],
        "description": "Extremely cheap. Good for high-volume simple classification.",
    },
}

# Task-to-model recommendations
TASK_MODEL_MAP: Dict[str, Dict[str, str]] = {
    "planning": {
        "recommended": "gpt-4o-mini",
        "premium": "gpt-4o",
        "budget": "gemini-1.5-flash",
        "reasoning": "o3-mini",
    },
    "research": {
        "recommended": "gpt-4o-mini",
        "premium": "claude-3-5-sonnet-20241022",
        "budget": "gemini-1.5-flash",
        "reasoning": "gpt-4o",
    },
    "analysis": {
        "recommended": "gpt-4o",
        "premium": "claude-3-5-sonnet-20241022",
        "budget": "gpt-4o-mini",
        "reasoning": "o1",
    },
    "report_generation": {
        "recommended": "claude-3-5-sonnet-20241022",
        "premium": "claude-3-opus-20240229",
        "budget": "gpt-4o-mini",
        "reasoning": "gpt-4o",
    },
    "summarization": {
        "recommended": "gpt-4o-mini",
        "premium": "gpt-4o",
        "budget": "gemini-1.5-flash",
        "reasoning": "gpt-4o-mini",
    },
    "memory": {
        "recommended": "gpt-4o-mini",
        "premium": "gpt-4o-mini",
        "budget": "gemini-1.5-flash",
        "reasoning": "gpt-4o-mini",
    },
}


def get_model_info(model_id: str) -> Optional[Dict[str, Any]]:
    """Get full info for a model."""
    return MODEL_REGISTRY.get(model_id)


def calculate_cost(model_id: str, input_tokens: int, output_tokens: int) -> float:
    """Calculate cost in USD for a given model call."""
    info = get_model_info(model_id)
    if not info:
        return 0.0
    input_cost = (input_tokens / 1_000_000) * info["input_cost_per_1m"]
    output_cost = (output_tokens / 1_000_000) * info["output_cost_per_1m"]
    return round(input_cost + output_cost, 8)


def get_cheaper_alternatives(
    current_model: str, task_type: str = "analysis"
) -> List[Dict[str, Any]]:
    """
    Return cheaper model alternatives that can handle the same task,
    along with how much would be saved per 1M tokens.
    """
    current_info = get_model_info(current_model)
    if not current_info:
        return []

    current_input_cost = current_info["input_cost_per_1m"]
    current_output_cost = current_info["output_cost_per_1m"]
    alternatives = []

    for model_id, info in MODEL_REGISTRY.items():
        if model_id == current_model:
            continue
        if info["provider"] != current_info["provider"] and info["tier"] in (
            "budget",
            "efficient",
        ):
            pass  # cross-provider suggestions allowed

        if (
            info["input_cost_per_1m"] < current_input_cost
            or info["output_cost_per_1m"] < current_output_cost
        ):
            input_savings = max(0, current_input_cost - info["input_cost_per_1m"])
            output_savings = max(0, current_output_cost - info["output_cost_per_1m"])
            total_savings_per_1m = input_savings + output_savings
            savings_pct = (
                (total_savings_per_1m / (current_input_cost + current_output_cost)) * 100
                if (current_input_cost + current_output_cost) > 0
                else 0
            )
            alternatives.append(
                {
                    "model_id": model_id,
                    "display_name": info["display_name"],
                    "provider": info["provider"],
                    "tier": info["tier"],
                    "quality": info["quality"],
                    "speed": info["speed"],
                    "input_cost_per_1m": info["input_cost_per_1m"],
                    "output_cost_per_1m": info["output_cost_per_1m"],
                    "savings_per_1m_tokens": round(total_savings_per_1m, 4),
                    "savings_percentage": round(savings_pct, 1),
                    "best_for": info["best_for"],
                    "description": info["description"],
                }
            )

    # Sort by savings percentage descending
    alternatives.sort(key=lambda x: x["savings_percentage"], reverse=True)
    return alternatives[:5]


def get_recommended_model_for_task(task_type: str, budget: str = "recommended") -> str:
    """Get the recommended model ID for a given task type and budget level."""
    task_map = TASK_MODEL_MAP.get(task_type, TASK_MODEL_MAP["analysis"])
    return task_map.get(budget, task_map["recommended"])
