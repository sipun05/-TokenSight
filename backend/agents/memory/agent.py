"""
Memory Agent - Responsible for storing and retrieving context
"""

from agents.base import BaseAgent
from typing import Dict, Any, List


class MemoryAgent(BaseAgent):
    """Manages user memory and context"""
    
    def __init__(self):
        super().__init__(name="MemoryAgent")
        self.memories: Dict[str, Any] = {}
    
    async def store_memory(self, key: str, content: str, memory_type: str) -> None:
        """Store a memory"""
        self.log("info", f"Storing memory: {key}")
        
        self.memories[key] = {
            "content": content,
            "type": memory_type,
            "timestamp": "2024-01-15"
        }
    
    async def retrieve_memory(self, key: str) -> Dict[str, Any]:
        """Retrieve a memory"""
        self.log("info", f"Retrieving memory: {key}")
        
        return self.memories.get(key, {})
    
    async def search_memories(self, query: str) -> List[Dict[str, Any]]:
        """Search memories"""
        self.log("info", f"Searching memories for: {query}")
        
        return list(self.memories.values())
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the memory agent"""
        action = input_data.get("action", "store")
        
        if action == "store":
            await self.store_memory(
                key=input_data.get("key", ""),
                content=input_data.get("content", ""),
                memory_type=input_data.get("type", "general")
            )
            return {"status": "success", "action": "stored"}
        
        elif action == "retrieve":
            memory = await self.retrieve_memory(input_data.get("key", ""))
            return {"status": "success", "memory": memory}
        
        elif action == "search":
            memories = await self.search_memories(input_data.get("query", ""))
            return {"status": "success", "memories": memories}
        
        return {"status": "error", "message": "Unknown action"}
