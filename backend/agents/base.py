"""
Base agent class with built-in token tracking support.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import logging

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """
    Base class for all agents.
    Subclasses call self.llm() to make tracked LLM calls.
    """

    def __init__(self, name: str, default_model: str = "gpt-4o-mini"):
        self.name = name
        self.default_model = default_model
        self.logger = logging.getLogger(f"agent.{name}")

    @abstractmethod
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the agent and return results including token usage."""
        pass

    async def llm(
        self,
        session_id: str,
        task_type: str,
        messages: List[Dict[str, str]],
        system_prompt: Optional[str] = None,
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Make an LLM call with automatic token tracking.
        Returns the full llm_call result dict.
        """
        from token_tracker.llm_client import llm_call
        return await llm_call(
            session_id=session_id,
            agent_name=self.name,
            task_type=task_type,
            messages=messages,
            model=model or self.default_model,
            temperature=temperature,
            max_tokens=max_tokens,
            system_prompt=system_prompt,
        )

    def log(self, level: str, message: str):
        """Log messages with agent name prefix."""
        msg = f"[{self.name}] {message}"
        if level == "info":
            self.logger.info(msg)
        elif level == "error":
            self.logger.error(msg)
        elif level == "debug":
            self.logger.debug(msg)
        elif level == "warning":
            self.logger.warning(msg)
