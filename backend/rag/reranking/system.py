"""
Reranking system - ranks documents by relevance
"""

import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class RerankingSystem:
    """Reranks documents based on relevance"""
    
    def rerank(self, documents: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
        """Rerank documents by relevance"""
        logger.info(f"Reranking {len(documents)} documents")
        
        # Simple relevance scoring - in production use a reranking model
        for i, doc in enumerate(documents):
            content = doc.get("content", "").lower()
            query_lower = query.lower()
            
            # Score based on query term frequency
            score = sum(1 for term in query_lower.split() if term in content)
            doc["relevance_score"] = score
            doc["rank"] = i
        
        # Sort by relevance score
        documents.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
        
        return documents
    
    def compress_context(self, documents: List[Dict[str, Any]]) -> str:
        """Compress and summarize documents"""
        logger.info(f"Compressing context from {len(documents)} documents")
        
        # Combine all documents into a single context
        context = "\n\n".join([
            f"Source: {doc.get('source', 'unknown')}\n{doc.get('content', '')}"
            for doc in documents
        ])
        
        # In production, use abstractive summarization
        return context[:2000]  # Limit context length
    
    async def process(self, documents: List[Dict[str, Any]], query: str) -> str:
        """Rerank and compress documents"""
        logger.info("Processing documents for RAG")
        
        reranked = self.rerank(documents, query)
        context = self.compress_context(reranked[:5])  # Use top 5 documents
        
        return context
