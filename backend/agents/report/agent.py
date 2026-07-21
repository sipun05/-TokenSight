"""
Report Agent - Generates professional structured reports using LLM.
"""

from agents.base import BaseAgent
from typing import Dict, Any
import json


REPORT_SYSTEM = """You are an expert report writer for TokenSight AI.
Write a comprehensive, well-structured professional research report.
Use markdown formatting with clear sections:
- Executive Summary
- Key Findings
- Detailed Analysis (SWOT, Trends, Risks)
- Strategic Recommendations
- Conclusion

Be specific, data-driven, and actionable. Use a professional but readable tone."""


class ReportAgent(BaseAgent):
    """Generates professional, structured reports from analysis results."""

    def __init__(self, model: str = "gpt-4o"):
        # Reports benefit from higher quality model
        super().__init__(name="ReportAgent", default_model=model)

    async def generate_report(
        self,
        query: str,
        analysis: Dict[str, Any],
        key_findings: list,
        session_id: str = "default",
        report_format: str = "markdown",
    ) -> Dict[str, Any]:
        """Generate a professional report from analysis data."""
        self.log("info", "Generating report...")

        swot = analysis.get("swot", {})
        trends = analysis.get("trends", [])
        risks = analysis.get("risks", [])
        sentiment = analysis.get("sentiment", "neutral")
        exec_summary = analysis.get("executive_summary", "")

        result = await self.llm(
            session_id=session_id,
            task_type="report_generation",
            system_prompt=REPORT_SYSTEM,
            messages=[{
                "role": "user",
                "content": (
                    f"Create a comprehensive report for: {query}\n\n"
                    f"Executive Summary: {exec_summary}\n"
                    f"Sentiment: {sentiment}\n\n"
                    f"SWOT Analysis:\n{json.dumps(swot, indent=2)}\n\n"
                    f"Key Trends:\n{json.dumps(trends, indent=2)}\n\n"
                    f"Risk Factors:\n{json.dumps(risks, indent=2)}\n\n"
                    f"Key Research Findings:\n" + "\n".join(f"- {f}" for f in key_findings[:5])
                )
            }],
            temperature=0.6,
        )

        content = result["content"]
        self.log("info", f"Report generated | {len(content)} chars | tokens: {result['total_tokens']} | cost: ${result['cost_usd']:.6f}")

        return {
            "title": f"Analysis Report: {query[:60]}",
            "content": content,
            "format": report_format,
            "status": "generated",
            "word_count": len(content.split()),
        }, result

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        query = input_data.get("query", "Research Report")
        analysis = input_data.get("analysis", {})
        key_findings = input_data.get("key_findings", [])
        session_id = input_data.get("session_id", "default")
        report_format = input_data.get("format", "markdown")

        report, llm_result = await self.generate_report(
            query=query,
            analysis=analysis,
            key_findings=key_findings,
            session_id=session_id,
            report_format=report_format,
        )

        return {
            "status": "success",
            "report": report,
            "token_usage": {
                "input_tokens": llm_result["input_tokens"],
                "output_tokens": llm_result["output_tokens"],
                "total_tokens": llm_result["total_tokens"],
                "cost_usd": llm_result["cost_usd"],
                "saved_usd": llm_result["saved_usd"],
                "model": llm_result["model"],
            },
        }
