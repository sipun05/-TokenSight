"""
Planner Agent - Responsible for task decomposition
"""

from agents.base import BaseAgent
from typing import Dict, Any, List
import json


class PlannerAgent(BaseAgent):
    """Decomposes complex tasks into smaller executable steps"""
    
    def __init__(self):
        super().__init__(name="PlannerAgent")
    
    async def plan(self, query: str) -> List[Dict[str, str]]:
        """
        Decompose a user query into a plan
        
        Args:
            query: User's high-level instruction
            
        Returns:
            List of tasks to execute
        """
        self.log("info", f"Planning task for query: {query}")
        
        # Mock LLM response - In production, this would call an LLM
        plan = [
            {"task_id": "1", "name": "Identify competitors", "description": "Find main competitors"},
            {"task_id": "2", "name": "Search recent developments", "description": "Gather latest news"},
            {"task_id": "3", "name": "Retrieve historical reports", "description": "Collect past analyses"},
            {"task_id": "4", "name": "Analyze market trends", "description": "Identify patterns"},
            {"task_id": "5", "name": "Generate insights", "description": "Create analysis"},
            {"task_id": "6", "name": "Create recommendations", "description": "Suggest actions"},
            {"task_id": "7", "name": "Build final report", "description": "Compile results"},
        ]
        
        self.log("info", f"Created plan with {len(plan)} steps")
        return plan
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the planner agent"""
        query = input_data.get("query", "")
        plan = await self.plan(query)
        
        return {
            "status": "success",
            "plan": plan,
            "step_count": len(plan)
        }
