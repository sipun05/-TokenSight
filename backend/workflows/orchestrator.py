"""
LangGraph Orchestrator - Orchestrates the full agent workflow.
All agents are token-tracked. Returns full token analytics with every run.
"""

import logging
import uuid
from typing import Dict, Any

from agents.planner.agent import PlannerAgent
from agents.research.agent import ResearchAgent
from agents.analysis.agent import AnalysisAgent
from agents.memory.agent import MemoryAgent
from agents.report.agent import ReportAgent
from rag.ingestion.pipeline import DataIngestionPipeline
from rag.retrieval.system import RetrievalSystem
from rag.reranking.system import RerankingSystem
from token_tracker import token_tracker

logger = logging.getLogger(__name__)


class LangGraphOrchestrator:
    """
    Orchestrates all agents sequentially.
    Each step passes session_id so the TokenTracker can aggregate usage.
    """

    def __init__(self):
        self.planner = PlannerAgent(model="gpt-4o-mini")   # cheap for planning
        self.research = ResearchAgent(model="gpt-4o-mini")  # cheap for research
        self.analysis = AnalysisAgent(model="gpt-4o")       # smarter for analysis
        self.memory = MemoryAgent(model="gpt-4o-mini")      # cheap for memory
        self.report = ReportAgent(model="gpt-4o")           # quality for reports

        self.ingestion = DataIngestionPipeline()
        self.retrieval = RetrievalSystem()
        self.reranking = RerankingSystem()

    async def execute_workflow(
        self, query: str, session_id: str = None
    ) -> Dict[str, Any]:
        """
        Execute the full pipeline and return results + full token analytics.

        Steps:
          1. Planner   → task decomposition
          2. Research  → information gathering
          3. Ingestion → data processing
          4. Retrieval → context assembly
          5. Analysis  → insight generation
          6. Memory    → context persistence
          7. Report    → professional report
        """
        if not session_id:
            session_id = str(uuid.uuid4())

        logger.info(f"[Orchestrator] Starting workflow | session={session_id} | query={query[:60]}...")

        results = {
            "session_id": session_id,
            "query": query,
            "status": "success",
            "steps": {},
        }

        try:
            # ── Step 1: Planning ─────────────────────────────────────────────
            logger.info("[Step 1] Planning")
            plan_result = await self.planner.execute({"query": query, "session_id": session_id})
            results["steps"]["planning"] = plan_result
            plan = plan_result.get("plan", [])

            # ── Step 2: Research ─────────────────────────────────────────────
            logger.info("[Step 2] Research")
            research_result = await self.research.execute({"query": query, "session_id": session_id})
            results["steps"]["research"] = research_result
            documents = research_result.get("documents", [])
            key_findings = research_result.get("key_findings", [])

            # ── Step 3: Ingestion ────────────────────────────────────────────
            logger.info("[Step 3] Data ingestion")
            processed_docs = await self.ingestion.process(documents)

            # ── Step 4: Retrieval & Reranking ────────────────────────────────
            logger.info("[Step 4] Retrieval & reranking")
            retrieved = await self.retrieval.retrieve(query, k=5)
            context = await self.reranking.process(retrieved, query)

            # ── Step 5: Analysis ─────────────────────────────────────────────
            logger.info("[Step 5] Analysis")
            analysis_result = await self.analysis.execute({
                "query": query,
                "documents": documents + retrieved,
                "session_id": session_id,
            })
            results["steps"]["analysis"] = analysis_result
            analysis = analysis_result.get("analysis", {})

            # ── Step 6: Memory ───────────────────────────────────────────────
            logger.info("[Step 6] Memory storage")
            await self.memory.execute({
                "action": "store",
                "key": f"session_{session_id}",
                "content": str(analysis),
                "type": "analysis",
                "session_id": session_id,
                "summarize": True,
            })

            # ── Step 7: Report ───────────────────────────────────────────────
            logger.info("[Step 7] Report generation")
            report_result = await self.report.execute({
                "query": query,
                "analysis": analysis,
                "key_findings": key_findings,
                "session_id": session_id,
                "format": "markdown",
            })
            results["steps"]["report"] = report_result

            # ── Token analytics ──────────────────────────────────────────────
            token_summary = token_tracker.get_session_summary(session_id)
            recommendations = token_tracker.get_recommendations(session_id)

            results["report"] = report_result.get("report", {})
            results["analysis"] = analysis
            results["plan"] = plan
            results["documents_found"] = len(documents)
            results["key_findings"] = key_findings
            results["token_analytics"] = {
                **token_summary,
                "recommendations": recommendations,
            }

            logger.info(
                f"[Orchestrator] Done | session={session_id} | "
                f"total_tokens={token_summary['summary']['total_tokens']} | "
                f"cost=${token_summary['summary']['total_cost_usd']:.6f} | "
                f"saved=${token_summary['summary']['total_saved_usd']:.6f}"
            )

        except Exception as e:
            logger.error(f"[Orchestrator] Workflow failed: {e}", exc_info=True)
            results["status"] = "error"
            results["error"] = str(e)
            # Still attach whatever token data we have
            try:
                results["token_analytics"] = token_tracker.get_session_summary(session_id)
            except Exception:
                pass

        return results
