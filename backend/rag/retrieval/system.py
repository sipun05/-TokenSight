"""
Retrieval system - implements hybrid search
"""

import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class RetrievalSystem:
    """Retrieves relevant documents using hybrid search"""
    
    def __init__(self):
        self.documents: List[Dict[str, Any]] = []
    
    def semantic_search(self, query_embedding: List[float], k: int = 5) -> List[Dict[str, Any]]:
        """Semantic search using vector similarity"""
        logger.info(f"Performing semantic search...")
        
        # Mock vector search - in production use pgvector
        return self.documents[:k]
    
    def keyword_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Keyword-based search"""
        logger.info(f"Performing keyword search for: {query}")
        
        # Simple keyword matching - in production use full-text search
        results = []
        query_terms = query.lower().split()
        
        for doc in self.documents:
            content = doc.get("content", "").lower()
            if any(term in content for term in query_terms):
                results.append(doc)
        
        return results[:k]
    
    def multi_query_search(self, queries: List[str], k: int = 5) -> List[Dict[str, Any]]:
        """Search using multiple queries"""
        logger.info(f"Performing multi-query search with {len(queries)} queries")
        
        all_results = []
        for query in queries:
            results = self.keyword_search(query, k)
            all_results.extend(results)
        
        # Remove duplicates
        seen = set()
        unique_results = []
        for doc in all_results:
            doc_id = doc.get("id", hash(doc.get("content", "")))
            if doc_id not in seen:
                seen.add(doc_id)
                unique_results.append(doc)
        
        return unique_results[:k*len(queries)]
    
    async def retrieve(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Retrieve relevant documents using hybrid search"""
        logger.info(f"Retrieving top {k} documents for: {query}")
        
        # Generate multiple search queries
        search_queries = [
            query,
            f"Competitors of {query}" if "competitor" not in query.lower() else query,
            f"Recent developments in {query}"
        ]
        
        # Hybrid search combining semantic and keyword
        semantic_results = self.semantic_search([], k)
        keyword_results = self.keyword_search(query, k)
        multi_results = self.multi_query_search(search_queries, k)
        
        # Combine and rank
        all_results = semantic_results + keyword_results + multi_results
        
        # Deduplicate and return top k
        seen = set()
        unique_results = []
        for doc in all_results:
            doc_id = doc.get("id", hash(doc.get("content", "")))
            if doc_id not in seen:
                seen.add(doc_id)
                unique_results.append(doc)
        
        return unique_results[:k]
