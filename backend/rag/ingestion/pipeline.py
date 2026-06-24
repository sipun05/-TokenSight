"""
Data ingestion pipeline
"""

import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class DataIngestionPipeline:
    """Processes raw data"""
    
    def remove_duplicates(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate documents"""
        logger.info("Removing duplicates...")
        seen = set()
        unique = []
        
        for doc in documents:
            content_hash = hash(doc.get("content", ""))
            if content_hash not in seen:
                seen.add(content_hash)
                unique.append(doc)
        
        return unique
    
    def clean_content(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Clean content (remove ads, navigation, etc.)"""
        logger.info("Cleaning content...")
        
        for doc in documents:
            # Remove common boilerplate content
            content = doc.get("content", "")
            # Simple cleaning - in production use more sophisticated methods
            doc["content"] = content[:500]  # Keep first 500 chars as example
        
        return documents
    
    def chunk_documents(self, documents: List[Dict[str, Any]], chunk_size: int = 500) -> List[Dict[str, Any]]:
        """Split documents into chunks"""
        logger.info(f"Chunking documents with size {chunk_size}...")
        
        chunks = []
        for doc in documents:
            content = doc.get("content", "")
            for i in range(0, len(content), chunk_size):
                chunk = {
                    **doc,
                    "content": content[i:i+chunk_size],
                    "chunk_index": i // chunk_size
                }
                chunks.append(chunk)
        
        return chunks
    
    def generate_embeddings(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate embeddings for documents"""
        logger.info("Generating embeddings...")
        
        # Mock embeddings - in production, use actual embedding model
        for doc in documents:
            doc["embedding"] = [0.1, 0.2, 0.3] * 10  # Mock 30-dim vector
        
        return documents
    
    async def process(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Run the complete pipeline"""
        logger.info(f"Processing {len(documents)} documents...")
        
        documents = self.remove_duplicates(documents)
        documents = self.clean_content(documents)
        documents = self.chunk_documents(documents)
        documents = self.generate_embeddings(documents)
        
        logger.info(f"Pipeline complete. Processed {len(documents)} chunks")
        return documents
