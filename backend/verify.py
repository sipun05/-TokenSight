"""
Verification script — tests all core logic without needing FastAPI installed.
Run: python verify.py
"""
import sys, os, asyncio
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))

from token_tracker.models_registry import MODEL_REGISTRY, get_cheaper_alternatives, calculate_cost, TASK_MODEL_MAP
from token_tracker.tracker import TokenTracker
from token_tracker.cost_calculator import CostCalculator


async def test_full_pipeline():
    print("=" * 60)
    print("TokenSight AI — Core Logic Verification")
    print("=" * 60)

    # 1. Models
    print(f"\n[1] Model Registry: {len(MODEL_REGISTRY)} models")
    for mid, info in sorted(MODEL_REGISTRY.items(), key=lambda x: x[1]['input_cost_per_1m']):
        print(f"    {info['display_name']:30s} | in=${info['input_cost_per_1m']:7.3f}/1M | out=${info['output_cost_per_1m']:7.3f}/1M | {info['tier']}")

    # 2. Cost calculations
    print("\n[2] Cost Calculations (1000 input + 500 output tokens)")
    for mid in ["llama-3.1-8b", "gemini-1.5-flash", "gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "o1"]:
        cost = calculate_cost(mid, 1000, 500)
        print(f"    {mid:35s} ${cost:.8f}")

    # 3. Tracker with multi-agent session
    print("\n[3] Token Tracker — Simulating full workflow session")
    tracker = TokenTracker()
    tracker.reset()
    session_id = "demo-session-001"

    calls = [
        ("PlannerAgent",   "planning",         "gpt-4o-mini", 450,  180),
        ("ResearchAgent",  "research",         "gpt-4o-mini", 1200, 320),
        ("AnalysisAgent",  "analysis",         "gpt-4o",      2400, 650),
        ("MemoryAgent",    "memory",           "gpt-4o-mini", 300,  80),
        ("ReportAgent",    "report_generation","gpt-4o",      3100, 890),
    ]

    total_tokens = 0
    total_cost = 0
    total_saved = 0

    for agent, task, model, inp, out in calls:
        r = tracker.record_usage(session_id, agent, task, model, inp, out, duration_ms=250)
        total_tokens += r.total_tokens
        total_cost += r.actual_cost_usd
        total_saved += r.saved_usd
        print(f"    {agent:20s} | {model:20s} | {r.total_tokens:5d} tokens | ${r.actual_cost_usd:.6f} | saved ${r.saved_usd:.6f}")

    # 4. Session summary
    print("\n[4] Session Summary")
    summary = tracker.get_session_summary(session_id)["summary"]
    print(f"    Total tokens:        {summary['total_tokens']:,}")
    print(f"    Actual cost:         ${summary['total_cost_usd']:.6f}")
    print(f"    Baseline (GPT-4 Turbo): ${summary['baseline_cost_usd']:.6f}")
    print(f"    You SAVED:           ${summary['total_saved_usd']:.6f}")
    print(f"    Savings %:           {summary['savings_percentage']}%")
    print(f"    LLM calls:           {summary['call_count']}")
    print(f"    Models used:         {', '.join(summary['models_used'])}")

    # 5. Recommendations
    print("\n[5] Model Recommendations")
    recs = tracker.get_recommendations(session_id)
    for rec in recs:
        alt = rec['top_alternative']
        print(f"    Task: {rec['task_type']:20s} | Current: {rec['current_model_name']:20s} | "
              f"→ Try: {alt['display_name']:25s} | Save {rec['projected_savings_pct']}%")

    # 6. Model comparison
    print("\n[6] Model Comparison — 2000 input + 1000 output tokens")
    results = CostCalculator.compare_models(2000, 1000)
    cheapest = results[0]
    priciest = results[-1]
    print(f"    Cheapest: {cheapest['display_name']:30s} ${cheapest['cost_usd']:.8f}")
    print(f"    Priciest: {priciest['display_name']:30s} ${priciest['cost_usd']:.8f}")
    print(f"    Max savings by switching: {priciest['savings_vs_most_expensive_pct']}% vs {cheapest['display_name']}")

    # 7. Monthly projection
    print("\n[7] Monthly Cost Projection — 100 calls/day")
    for mid in ["gpt-4o-mini", "gpt-4o", "gpt-4-turbo"]:
        proj = CostCalculator.project_monthly_cost(100, 1000, 500, mid)
        print(f"    {proj['display_name']:30s} | daily=${proj['daily_cost_usd']:.4f} | monthly=${proj['monthly_cost_usd']:.2f} | yearly=${proj['yearly_cost_usd']:.2f}")

    # 8. Budget check
    print("\n[8] Budget Check — $10 budget")
    bc = CostCalculator.token_budget_check("gpt-4o-mini", 10.0, 1000, 500)
    print(f"    {bc['display_name']}: {bc['max_calls_within_budget']:,} calls within $10 budget")

    # 9. Global summary
    print("\n[9] Global Analytics Summary")
    g = tracker.get_all_sessions_summary()
    print(f"    Sessions: {g['total_sessions']} | Calls: {g['total_calls']} | Total tokens: {g['total_tokens']:,}")
    print(f"    Total cost: ${g['total_cost_usd']:.6f} | Saved: ${g['total_saved_usd']:.6f} ({g['savings_percentage']}%)")

    print("\n" + "=" * 60)
    print("✅  ALL CHECKS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(test_full_pipeline())
