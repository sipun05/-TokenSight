"""
Planner Agent - Decomposes user query into an execution plan using LLM.
"""

import json
from agents.base import BaseAgent
from typing import Dict, Any, List


PLANNER_SYSTEM = """You are a strategic research planner for TokenSight AI.
Given a user's research query, decompose it into a clear, ordered list of 5-7 tasks.
Return ONLY valid JSON in this exact format:
{
  "steps": [
    {"task_id": "1", "name": "short name", "description": "what to do"},
    ...
  ]
}"""


class PlannerAgent(BaseAgent):
    """Decomposes complex research tasks into smaller executable steps."""

    def __init__(self, model: str = "gpt-4o-mini"):
        super().__init__(name="PlannerAgent", default_model=model)

    async def plan(self, query: str, session_id: str = "default") -> List[Dict[str, str]]:
        """Decompose a user query into a plan."""
        self.log("info", f"Planning task for: {query[:80]}...")

        result = await self.llm(
            session_id=session_id,
            task_type="planning",
            system_prompt=PLANNER_SYSTEM,
            messages=[{"role": "user", "content": f"Research query: {query}"}],
            temperature=0.3,
        )

        content = result["content"]
        try:
            parsed = json.loads(content)
            steps = parsed.get("steps", [])
        except json.JSONDecodeError:
            # Fallback: parse manually if LLM didn't return clean JSON
            steps = [
                {"task_id": "1", "name": "Identify key entities", "description": f"Extract main subjects from: {query}"},
                {"task_id": "2", "name": "Search recent data", "description": "Gather latest information from web sources"},
                {"task_id": "3", "name": "Retrieve documents", "description": "Pull relevant internal documents"},
                {"task_id": "4", "name": "Trend analysis", "description": "Identify patterns and trends"},
                {"task_id": "5", "name": "SWOT analysis", "description": "Evaluate strengths, weaknesses, opportunities, threats"},
                {"task_id": "6", "name": "Risk assessment", "description": "Identify and prioritize risks"},
                {"task_id": "7", "name": "Draft report", "description": "Compile findings into structured report"},
            ]

        self.log("info", f"Plan created: {len(steps)} steps | tokens used: {result['total_tokens']} | cost: ${result['cost_usd']:.6f}")
        return steps, result

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        query = input_data.get("query", "")
        session_id = input_data.get("session_id", "default")
        steps, llm_result = await self.plan(query, session_id)

        return {
            "status": "success",
            "plan": steps,
            "step_count": len(steps),
            "token_usage": {
                "input_tokens": llm_result["input_tokens"],
                "output_tokens": llm_result["output_tokens"],
                "total_tokens": llm_result["total_tokens"],
                "cost_usd": llm_result["cost_usd"],
                "saved_usd": llm_result["saved_usd"],
                "model": llm_result["model"],
            },
        }
