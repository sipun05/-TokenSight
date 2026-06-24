"""
MCP Router - Central point for all MCP communications
"""

import logging
from typing import Dict, Any
from mcp.servers.gmail.server import GmailMCPServer
from mcp.servers.github.server import GitHubMCPServer
from mcp.servers.slack.server import SlackMCPServer
from mcp.servers.gdrive.server import GoogleDriveMCPServer

logger = logging.getLogger(__name__)


class MCPRouter:
    """Routes requests to appropriate MCP servers"""
    
    def __init__(self):
        self.gmail = GmailMCPServer()
        self.github = GitHubMCPServer()
        self.slack = SlackMCPServer()
        self.gdrive = GoogleDriveMCPServer()
    
    async def route_request(self, service: str, method: str, **kwargs) -> Any:
        """Route a request to the appropriate MCP server"""
        logger.info(f"Routing request to {service}.{method}")
        
        if service == "gmail":
            return await getattr(self.gmail, method)(**kwargs)
        elif service == "github":
            return await getattr(self.github, method)(**kwargs)
        elif service == "slack":
            return await getattr(self.slack, method)(**kwargs)
        elif service == "gdrive":
            return await getattr(self.gdrive, method)(**kwargs)
        else:
            logger.error(f"Unknown service: {service}")
            raise ValueError(f"Unknown MCP service: {service}")
