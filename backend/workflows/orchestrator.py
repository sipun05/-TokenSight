"""
LangGraph Orchestrator - Orchestrates the AI workflow
"""

import logging
from typing import Dict, Any
from agents.planner.agent import PlannerAgent
from agents.research.agent import ResearchAgent
from agents.analysis.agent import AnalysisAgent
from agents.memory.agent import MemoryAgent
from agents.report.agent import ReportAgent
from rag.ingestion.pipeline import DataIngestionPipeline
from rag.retrieval.system import RetrievalSystem
from rag.reranking.system import RerankingSystem

logger = logging.getLogger(__name__)


class LangGraphOrchestrator:
    """Orchestrates the workflow of all agents"""
    
    def __init__(self):
        # Initialize agents
        self.planner = PlannerAgent()
        self.research = ResearchAgent()
        self.analysis = AnalysisAgent()
        self.memory = MemoryAgent()
        self.report = ReportAgent()
        
        # Initialize RAG components
        self.ingestion = DataIngestionPipeline()
        self.retrieval = RetrievalSystem()
        self.reranking = RerankingSystem()
    
    async def execute_workflow(self, query: str) -> Dict[str, Any]:
        """
        Execute the complete workflow:
        1. Planner: Decompose task
        2. Research: Gather information
        3. Ingestion: Process data
        4. Retrieval & Reranking: Get relevant context
        5. Analysis: Generate insights
        6. Memory: Store findings
        7. Report: Create report
        """
        logger.info(f"Starting workflow for query: {query}")
        
        try:
            # Step 1: Planning
            logger.info("Step 1: Planning task decomposition")
            plan_result = await self.planner.execute({"query": query})
            plan = plan_result.get("plan", [])
            
            # Step 2: Research
            logger.info("Step 2: Gathering information")
            research_result = await self.research.execute({"query": query})
            documents = research_result.get("documents", [])
            
            # Step 3: Data Ingestion
            logger.info("Step 3: Processing data")
            processed_docs = await self.ingestion.process(documents)
            
            # Step 4: Retrieval & Reranking
            logger.info("Step 4: Retrieving and ranking documents")
            retrieved_docs = await self.retrieval.retrieve(query, k=5)
            context = await self.reranking.process(retrieved_docs, query)
            
            # Step 5: Analysis
            logger.info("Step 5: Analyzing information")
            analysis_result = await self.analysis.execute({"documents": retrieved_docs})
            
            # Step 6: Memory
            logger.info("Step 6: Storing findings in memory")
            await self.memory.execute({
                "action": "store",
                "key": f"analysis_{query[:20]}",
                "content": str(analysis_result),
                "type": "analysis"
            })
            
            # Step 7: Report
            logger.info("Step 7: Generating report")
            report_result = await self.report.execute({
                "analysis": analysis_result.get("analysis", {}),
                "format": "html"
            })
            
            logger.info("Workflow completed successfully")
            
            return {
                "status": "success",
                "plan": plan,
                "documents_found": len(documents),
                "analysis": analysis_result.get("analysis", {}),
                "report": report_result.get("report", {}),
                "context": context
            }
            
        except Exception as e:
            logger.error(f"Workflow execution failed: {e}")
            return {
                "status": "error",
                "message": str(e)
            }
