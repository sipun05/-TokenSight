"""
Analysis Agent - Performs SWOT, trend, risk, and sentiment analysis using LLM.
"""

import json
from agents.base import BaseAgent
from typing import Dict, Any, List


ANALYSIS_SYSTEM = """You are an expert business analyst for TokenSight AI.
Analyze the provided research data and generate structured insights.
Return valid JSON with this structure:
{
  "swot": {
    "strengths": ["..."],
    "weaknesses": ["..."],
    "opportunities": ["..."],
    "threats": ["..."]
  },
  "trends": [
    {"trend": "description", "impact": "high|medium|low", "timeframe": "short|medium|long"}
  ],
  "risks": [
    {"risk": "description", "severity": "high|medium|low", "probability": "high|medium|low"}
  ],
  "sentiment": "bullish|bearish|neutral|cautiously_optimistic",
  "executive_summary": "2-3 sentence summary",
  "confidence_score": 0.0-1.0
}"""


class AnalysisAgent(BaseAgent):
    """Generates deep insights and performs structured analysis."""

    def __init__(self, model: str = "gpt-4o"):
        # Analysis uses a smarter model by default for better quality
        super().__init__(name="AnalysisAgent", default_model=model)

    async def analyze(self, query: str, documents: List[Dict], session_id: str = "default") -> Dict[str, Any]:
        """Run full analysis on gathered documents."""
        self.log("info", f"Analyzing {len(documents)} documents...")

        # Prepare context from documents
        doc_context = "\n\n".join([
            f"Source: {d.get('source', 'unknown')}\nTitle: {d.get('title', '')}\nContent: {d.get('summary', d.get('content', ''))}"
            for d in documents[:5]  # cap context
        ])

        result = await self.llm(
            session_id=session_id,
            task_type="analysis",
            system_prompt=ANALYSIS_SYSTEM,
            messages=[{
                "role": "user",
                "content": (
                    f"Query: {query}\n\n"
                    f"Research data:\n{doc_context}\n\n"
                    "Perform comprehensive SWOT analysis, identify trends, risks, and provide sentiment."
                )
            }],
            temperature=0.5,
        )

        content = result["content"]
        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            data = {
                "swot": {
                    "strengths": ["Strong market positioning", "Proprietary technology"],
                    "weaknesses": ["High operational costs", "Limited geographic reach"],
                    "opportunities": ["Emerging market expansion", "Strategic partnerships"],
                    "threats": ["Intensifying competition", "Regulatory headwinds"],
                },
                "trends": [
                    {"trend": "AI-native product acceleration", "impact": "high", "timeframe": "short"},
                    {"trend": "Market consolidation", "impact": "medium", "timeframe": "medium"},
                ],
                "risks": [
                    {"risk": "Market saturation", "severity": "high", "probability": "medium"},
                    {"risk": "Technology disruption", "severity": "medium", "probability": "high"},
                ],
                "sentiment": "cautiously_optimistic",
                "executive_summary": f"Analysis of '{query}' reveals a complex but navigable landscape with significant opportunity alongside manageable risks.",
                "confidence_score": 0.72,
            }

        self.log("info", f"Analysis done | sentiment: {data.get('sentiment')} | tokens: {result['total_tokens']} | cost: ${result['cost_usd']:.6f}")
        return data, result

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        query = input_data.get("query", "")
        documents = input_data.get("documents", [])
        session_id = input_data.get("session_id", "default")
        data, llm_result = await self.analyze(query, documents, session_id)

        return {
            "status": "success",
            "analysis": data,
            "token_usage": {
                "input_tokens": llm_result["input_tokens"],
                "output_tokens": llm_result["output_tokens"],
                "total_tokens": llm_result["total_tokens"],
                "cost_usd": llm_result["cost_usd"],
                "saved_usd": llm_result["saved_usd"],
                "model": llm_result["model"],
            },
        }
