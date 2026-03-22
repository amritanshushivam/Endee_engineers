"""
Semantic Search Engine using Endee Vector Database
Main application logic
"""
import logging
from typing import List, Dict, Any
import uuid
from datetime import datetime

from vector_db import VectorDatabase
from embeddings import EmbeddingGenerator
from config import AppConfig

logger = logging.getLogger(__name__)

class SemanticSearchEngine:
    """
    Semantic search engine powered by Endee Vector Database
    Enables similarity-based search on unstructured data
    
    The main idea here is to convert documents to vector embeddings,
    store them in Endee, then use those vectors to find semantically
    similar documents. Way better than keyword matching because it
    actually understands meaning.
    """
    
    def __init__(self):
        """Initialize the semantic search engine"""
        # Load config from environment - keeps API keys and settings separate
        self.config = AppConfig()
        # Initialize the vector database connection
        # Using Endee because it's optimized for high-dimensional vectors
        self.vector_db = VectorDatabase()
        # Embedding generator converts text to vectors (using OpenAI by default)
        # Could switch to local models if needed for privacy/cost
        self.embedding_gen = EmbeddingGenerator(provider="openai")
        # Keep track of indexed documents locally for reference
        self.documents = []
        logger.info("Semantic Search Engine initialized")
    
    def index_documents(self, documents: List[Dict[str, Any]]) -> bool:
        """
        Index documents by converting them to embeddings and storing in Endee
        
        The process:
        1. Extract text from each document
        2. Convert text to embeddings (1536-dimensional vectors)
        3. Store in Endee with metadata for retrieval
        4. Keep local copy for reference
        
        Args:
            documents: List of documents with 'id' and 'text' fields
            
        Returns:
            bool: Success status
        """
        try:
            logger.info(f"Indexing {len(documents)} documents")
            
            # First, extract all text from documents for batch embedding
            # Batch processing is more efficient than one-by-one
            texts = [doc.get('text', '') for doc in documents]
            # Convert all texts to embeddings at once (faster than individual requests)
            embeddings = self.embedding_gen.generate_embeddings_batch(texts)
            
            # If embeddings failed (API error, invalid input, etc.), bail out early
            if not embeddings:
                logger.error("Failed to generate embeddings")
                return False
            
            # Prepare vectors for insertion into Endee
            # Each vector includes the embedding values, metadata, and original text
            # Metadata helps us filter and trace results back to the source
            vectors_to_insert = []
            for doc, embedding in zip(documents, embeddings):
                # Create vector object in Endee format
                vector_obj = {
                    'id': doc.get('id', str(uuid.uuid4())),  # Use provided ID or generate one
                    'values': embedding,  # The actual 1536-dimensional vector
                    'metadata': {
                        'text': doc.get('text', ''),  # Original text for display
                        'source': doc.get('source', ''),  # Where this doc came from
                        'timestamp': datetime.now().isoformat()  # When it was indexed
                    }
                }
                vectors_to_insert.append(vector_obj)
                self.documents.append(vector_obj)  # Keep local cache
            
            # Insert into Endee
            success = self.vector_db.insert_vectors(vectors_to_insert)
            
            if success:
                logger.info(f"Successfully indexed {len(documents)} documents")
            
            return success
        
        except Exception as e:
            logger.error(f"Failed to index documents: {str(e)}")
            return False
    
    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Perform semantic search on indexed documents
        
        How it works:
        - User types a natural language query
        - We convert it to an embedding (same way as documents)
        - Compare query vector to all document vectors using similarity
        - Return the most similar documents ranked by score
        
        Args:
            query: Search query text (natural language)
            top_k: Number of top results to return (default 5)
            
        Returns:
            List of relevant documents sorted by similarity score
        """
        try:
            logger.info(f"Performing semantic search: {query}")
            
            # Convert the user's query to the same embedding space as documents
            # This is the key - both documents and queries must be in same vector space
            query_embedding = self.embedding_gen.generate_embedding(query)
            
            # Check if embedding generation succeeded
            if not query_embedding:
                logger.error("Failed to generate query embedding")
                return []
            
            # Now query Endee's vector database
            # It finds the K vectors most similar to our query vector
            # Using cosine distance or similar metrics
            results = self.vector_db.search(query_embedding, top_k=top_k)
            
            logger.info(f"Found {len(results)} results for query")
            return results
        
        except Exception as e:
            logger.error(f"Search failed: {str(e)}")
            return []
    
    def add_document(self, text: str, source: str = "", doc_id: str = None) -> bool:
        """Add a single document to the index"""
        doc = {
            'id': doc_id or str(uuid.uuid4()),
            'text': text,
            'source': source
        }
        return self.index_documents([doc])
    
    def get_status(self) -> Dict[str, Any]:
        """Get status of the search engine"""
        return {
            'app_name': self.config.APP_NAME,
            'version': self.config.VERSION,
            'indexed_documents': len(self.documents),
            'db_info': self.vector_db.get_collection_info(),
            'embedding_provider': 'openai',
            'status': 'ready'
        }


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize engine
    engine = SemanticSearchEngine()
    
    # Sample documents
    sample_docs = [
        {
            'id': '1',
            'text': 'Endee Engineers manufactures gas monitoring and analytical instruments',
            'source': 'company_overview'
        },
        {
            'id': '2',
            'text': 'Environmental monitoring solutions for industrial safety',
            'source': 'products'
        },
        {
            'id': '3',
            'text': 'Vector databases enable semantic search and RAG applications',
            'source': 'technology'
        }
    ]
    
    # Index documents
    success = engine.index_documents(sample_docs)
    logger.info(f"Indexing status: {success}")
    
    # Perform search
    results = engine.search("monitoring equipment", top_k=2)
    logger.info(f"Search results: {results}")
    
    # Get status
    status = engine.get_status()
    logger.info(f"Engine status: {status}")
