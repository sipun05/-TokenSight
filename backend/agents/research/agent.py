"""
Research Agent - Responsible for information gathering
"""

from agents.base import BaseAgent
from typing import Dict, Any, List


class ResearchAgent(BaseAgent):
    """Gathers information from multiple sources"""
    
    def __init__(self):
        super().__init__(name="ResearchAgent")
    
    async def search_web(self, query: str) -> List[Dict[str, str]]:
        """Search the web"""
        self.log("info", f"Searching web for: {query}")
        
        # Mock web search results
        return [
            {
                "title": "Sample Article 1",
                "source": "https://example.com/article1",
                "content": "This is a sample article content...",
                "date": "2024-01-15"
            },
            {
                "title": "Sample Article 2",
                "source": "https://example.com/article2",
                "content": "Another sample article...",
                "date": "2024-01-14"
            }
        ]
    
    async def search_documents(self, query: str) -> List[Dict[str, str]]:
        """Search internal documents"""
        self.log("info", f"Searching documents for: {query}")
        
        return [
            {
                "title": "Internal Report",
                "source": "documents/report.pdf",
                "content": "Internal document content...",
                "date": "2024-01-10"
            }
        ]
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the research agent"""
        query = input_data.get("query", "")
        
        web_results = await self.search_web(query)
        doc_results = await self.search_documents(query)
        
        all_results = web_results + doc_results
        
        self.log("info", f"Collected {len(all_results)} documents")
        
        return {
            "status": "success",
            "documents": all_results,
            "document_count": len(all_results)
        }
