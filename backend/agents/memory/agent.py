"""
Memory Agent - Stores and retrieves context. Uses LLM to generate summaries.
Token-tracked for all LLM operations.
"""

from datetime import datetime
from agents.base import BaseAgent
from typing import Dict, Any, List


MEMORY_SYSTEM = """You are a memory management assistant for TokenSight AI.
Summarize the provided analysis or content into a compact, searchable memory entry.
Return a single concise paragraph (max 100 words) capturing the key information."""


class MemoryAgent(BaseAgent):
    """Manages user memory, context, and preference learning."""

    def __init__(self, model: str = "gpt-4o-mini"):
        super().__init__(name="MemoryAgent", default_model=model)
        # In-process store (replace with DB in production)
        self.memories: Dict[str, Any] = {}

    async def store_memory(
        self,
        key: str,
        content: str,
        memory_type: str,
        session_id: str = "default",
        summarize: bool = True,
    ) -> Dict[str, Any]:
        """Store and optionally summarize content into memory."""
        self.log("info", f"Storing memory: {key}")

        token_usage = None
        stored_content = content

        if summarize and len(content) > 200:
            result = await self.llm(
                session_id=session_id,
                task_type="memory",
                system_prompt=MEMORY_SYSTEM,
                messages=[{"role": "user", "content": f"Summarize for memory storage:\n\n{content[:2000]}"}],
                temperature=0.3,
                max_tokens=150,
            )
            stored_content = result["content"]
            token_usage = {
                "input_tokens": result["input_tokens"],
                "output_tokens": result["output_tokens"],
                "total_tokens": result["total_tokens"],
                "cost_usd": result["cost_usd"],
                "saved_usd": result["saved_usd"],
                "model": result["model"],
            }

        self.memories[key] = {
            "content": stored_content,
            "original_length": len(content),
            "type": memory_type,
            "timestamp": datetime.utcnow().isoformat(),
        }

        return {"stored": True, "key": key, "token_usage": token_usage}

    async def retrieve_memory(self, key: str) -> Dict[str, Any]:
        """Retrieve a memory by key."""
        self.log("info", f"Retrieving memory: {key}")
        return self.memories.get(key, {})

    async def search_memories(self, query: str) -> List[Dict[str, Any]]:
        """Simple keyword search over stored memories."""
        self.log("info", f"Searching memories: {query}")
        query_lower = query.lower()
        return [
            {"key": k, **v}
            for k, v in self.memories.items()
            if query_lower in v.get("content", "").lower()
        ]

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        action = input_data.get("action", "store")
        session_id = input_data.get("session_id", "default")

        if action == "store":
            result = await self.store_memory(
                key=input_data.get("key", ""),
                content=input_data.get("content", ""),
                memory_type=input_data.get("type", "general"),
                session_id=session_id,
                summarize=input_data.get("summarize", True),
            )
            return {"status": "success", "action": "stored", **result}

        elif action == "retrieve":
            memory = await self.retrieve_memory(input_data.get("key", ""))
            return {"status": "success", "memory": memory}

        elif action == "search":
            memories = await self.search_memories(input_data.get("query", ""))
            return {"status": "success", "memories": memories}

        return {"status": "error", "message": "Unknown action"}
