"""
MCP Gmail Server
"""

import logging

logger = logging.getLogger(__name__)


class GmailMCPServer:
    """Model Context Protocol server for Gmail"""
    
    async def list_emails(self, limit: int = 10) -> list:
        """List recent emails"""
        logger.info(f"Listing {limit} recent emails")
        
        # Mock email data
        return [
            {"id": "1", "subject": "Sample email 1", "from": "sender@example.com"},
            {"id": "2", "subject": "Sample email 2", "from": "other@example.com"},
        ]
    
    async def search_emails(self, query: str) -> list:
        """Search emails"""
        logger.info(f"Searching emails for: {query}")
        return []
    
    async def send_email(self, to: str, subject: str, body: str) -> bool:
        """Send an email"""
        logger.info(f"Sending email to {to}")
        return True
