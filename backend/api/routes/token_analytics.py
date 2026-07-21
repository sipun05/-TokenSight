"""
Token Analytics API Routes
Exposes token usage, cost tracking, savings, and model recommendations.
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from pydantic import BaseModel

from token_tracker import token_tracker
from token_tracker.models_registry import (
    MODEL_REGISTRY,
    get_cheaper_alternatives,
    get_recommended_model_for_task,
)
from token_tracker.cost_calculator import CostCalculator

router = APIRouter()


# ─── Request/Response Models ────────────────────────────────────────────────

class ModelCompareRequest(BaseModel):
    input_tokens: int = 1000
    output_tokens: int = 500
    model_ids: Optional[List[str]] = None


class ProjectionRequest(BaseModel):
    model_id: str
    daily_calls: int
    avg_input_tokens: int = 500
    avg_output_tokens: int = 300


class BudgetCheckRequest(BaseModel):
    model_id: str
    budget_usd: float
    avg_input_tokens: int = 500
    avg_output_tokens: int = 300


# ─── Routes ─────────────────────────────────────────────────────────────────

@router.get("/token-analytics/overview")
async def get_token_overview():
    """
    Global token usage overview across all sessions.
    Includes total tokens burned, cost, savings, hourly burn, and per-model breakdown.
    """
    return token_tracker.get_all_sessions_summary()


@router.get("/token-analytics/session/{session_id}")
async def get_session_analytics(session_id: str):
    """
    Full token analytics for a specific workflow session.
    Includes per-agent breakdown, per-model breakdown, and individual call records.
    """
    summary = token_tracker.get_session_summary(session_id)
    if not summary["records"]:
        raise HTTPException(status_code=404, detail=f"No token data found for session '{session_id}'")
    return summary


@router.get("/token-analytics/recommendations")
async def get_recommendations(session_id: Optional[str] = Query(None)):
    """
    Model efficiency recommendations.
    Shows which models you used for each task type, how much they cost,
    and which cheaper alternatives could save you money — with projected savings.
    
    Pass ?session_id=... to scope recommendations to a specific run,
    or omit to get recommendations across all sessions.
    """
    recs = token_tracker.get_recommendations(session_id)
    
    global_stats = token_tracker.get_all_sessions_summary()
    total_saved = global_stats.get("total_saved_usd", 0)
    total_cost = global_stats.get("total_cost_usd", 0)
    
    return {
        "recommendations": recs,
        "context": {
            "total_actual_cost_usd": round(total_cost, 6),
            "total_saved_vs_baseline_usd": round(total_saved, 6),
            "baseline_model": "gpt-4-turbo",
            "message": (
                f"By using efficient models, you've saved ${total_saved:.4f} "
                f"compared to running everything on GPT-4 Turbo."
            ),
        },
    }


@router.get("/token-analytics/models")
async def list_models():
    """
    List all tracked model options with pricing, capabilities, and best-use cases.
    """
    models_out = []
    for model_id, info in MODEL_REGISTRY.items():
        models_out.append({
            "model_id": model_id,
            **info,
        })
    # Sort by cost (cheapest input first)
    models_out.sort(key=lambda x: x["input_cost_per_1m"])
    return {"models": models_out, "count": len(models_out)}


@router.get("/token-analytics/models/{model_id}/alternatives")
async def get_model_alternatives(
    model_id: str,
    task_type: str = Query("analysis"),
):
    """
    Get cheaper alternatives for a given model, with projected savings.
    """
    info = MODEL_REGISTRY.get(model_id)
    if not info:
        raise HTTPException(status_code=404, detail=f"Model '{model_id}' not found in registry")
    alternatives = get_cheaper_alternatives(model_id, task_type)
    return {
        "current_model": {
            "model_id": model_id,
            **info,
        },
        "alternatives": alternatives,
        "count": len(alternatives),
    }


@router.post("/token-analytics/compare-models")
async def compare_models(request: ModelCompareRequest):
    """
    Compare the cost of running a prompt across multiple models.
    Useful for deciding which model to use before a task.
    """
    results = CostCalculator.compare_models(
        input_tokens=request.input_tokens,
        output_tokens=request.output_tokens,
        model_ids=request.model_ids,
    )
    cheapest = results[0] if results else None
    most_expensive = results[-1] if results else None

    return {
        "input_tokens": request.input_tokens,
        "output_tokens": request.output_tokens,
        "total_tokens": request.input_tokens + request.output_tokens,
        "comparison": results,
        "insight": (
            f"Cheapest: {cheapest['display_name']} (${cheapest['cost_usd']:.6f}) | "
            f"Most expensive: {most_expensive['display_name']} (${most_expensive['cost_usd']:.6f}) | "
            f"Potential savings: {results[-1]['savings_vs_most_expensive_pct'] if results else 0}%"
        ) if cheapest and most_expensive else "No models to compare",
    }


@router.post("/token-analytics/project-cost")
async def project_cost(request: ProjectionRequest):
    """
    Project monthly and yearly cost for a given usage pattern.
    """
    if request.model_id not in MODEL_REGISTRY:
        raise HTTPException(status_code=404, detail=f"Model '{request.model_id}' not found")
    return CostCalculator.project_monthly_cost(
        daily_calls=request.daily_calls,
        avg_input_tokens=request.avg_input_tokens,
        avg_output_tokens=request.avg_output_tokens,
        model_id=request.model_id,
    )


@router.post("/token-analytics/budget-check")
async def budget_check(request: BudgetCheckRequest):
    """
    Given a dollar budget, find out how many LLM calls you can afford.
    """
    if request.model_id not in MODEL_REGISTRY:
        raise HTTPException(status_code=404, detail=f"Model '{request.model_id}' not found")
    return CostCalculator.token_budget_check(
        model_id=request.model_id,
        budget_usd=request.budget_usd,
        avg_input_tokens=request.avg_input_tokens,
        avg_output_tokens=request.avg_output_tokens,
    )


@router.get("/token-analytics/savings-summary")
async def get_savings_summary():
    """
    High-level savings summary — the main 'token savings' headline numbers
    shown on the dashboard.
    """
    overview = token_tracker.get_all_sessions_summary()
    recs = token_tracker.get_recommendations()

    projected_additional_savings = sum(r.get("projected_savings_usd", 0) for r in recs)

    return {
        "headline": {
            "tokens_burned": overview.get("total_tokens", 0),
            "actual_cost_usd": overview.get("total_cost_usd", 0),
            "baseline_cost_usd": overview.get("baseline_cost_usd", 0),
            "already_saved_usd": overview.get("total_saved_usd", 0),
            "savings_percentage": overview.get("savings_percentage", 0),
            "projected_additional_savings_usd": round(projected_additional_savings, 6),
        },
        "breakdown_by_model": overview.get("model_usage", []),
        "hourly_burn": overview.get("hourly_burn", []),
        "top_recommendations": recs[:3],
        "message": _savings_message(overview.get("total_saved_usd", 0), overview.get("savings_percentage", 0)),
    }


def _savings_message(saved: float, pct: float) -> str:
    if saved == 0:
        return "Run your first analysis to start tracking token savings."
    if pct >= 80:
        return f"Outstanding! You've saved ${saved:.4f} ({pct:.1f}% vs GPT-4 Turbo baseline) by choosing efficient models."
    if pct >= 50:
        return f"Great savings! ${saved:.4f} saved ({pct:.1f}%) by using the right model for each task."
    if pct >= 20:
        return f"You've saved ${saved:.4f} ({pct:.1f}%). Check recommendations to save even more."
    return f"You've saved ${saved:.4f} so far. Follow recommendations to maximize savings."
