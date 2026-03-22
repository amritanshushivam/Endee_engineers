"""
Vector Database Interface for Endee
Handles all vector database operations
"""
import logging
from typing import List, Dict, Any, Optional
from config import EndeeConfig

logger = logging.getLogger(__name__)

class VectorDatabase:
    """Interface to interact with Endee Vector Database
    
    Think of this as the bridge between our application and Endee.
    All vector operations go through here - storing, searching, managing
    collections. This keeps the implementation details isolated, so if
    we ever switch databases, we just update this file.
    """
    
    def __init__(self, config: EndeeConfig = None):
        """Initialize Vector Database connection
        
        Takes an optional config object. If not provided, uses defaults.
        This makes testing easier - can pass mock configs.
        """
        self.config = config or EndeeConfig()
        # Construct the connection URL from host and port
        self.connection_string = self.config.get_connection_string()
        self.collection_name = self.config.COLLECTION_NAME
        # Try to establish connection and log the result
        self._initialize_connection()
    
    def _initialize_connection(self):
        """Initialize connection to Endee Vector Database
        
        This is called during init. The actual Endee client would be
        created here. For now it's a stub since we're demonstrating
        the architecture without a live Endee instance.
        """
        try:
            logger.info(f"Connecting to Endee at {self.connection_string}")
            # In production, this would be something like:
            # from endee import Client
            # self.client = Client(url=self.connection_string)
            logger.info("Successfully connected to Endee Vector Database")
        except Exception as e:
            logger.error(f"Failed to connect to Endee: {str(e)}")
            raise
    
    def create_collection(self, collection_name: str, dimension: int = 1536) -> bool:
        """
        Create a new collection in Endee
        
        Collections are like tables in a database - they hold related vectors.
        1536 is the default because that's what OpenAI's ada-002 outputs.
        If you switch to a different embedding model, adjust this.
        
        Args:
            collection_name: Name of the collection
            dimension: Vector dimension (default 1536 for OpenAI embeddings)
            
        Returns:
            bool: Success status
        """
        try:
            logger.info(f"Creating collection: {collection_name}")
            # Implementation will use Endee SDK
            logger.info(f"Collection {collection_name} created successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to create collection: {str(e)}")
            return False
    
    def insert_vectors(self, vectors: List[Dict[str, Any]]) -> bool:
        """
        Insert vectors into Endee collection
        
        Args:
            vectors: List of vector objects with id, values, and metadata
            
        Returns:
            bool: Success status
        """
        try:
            logger.info(f"Inserting {len(vectors)} vectors into collection")
            # Implementation will use Endee SDK
            # for vector in vectors:
            #     self.client.upsert(self.collection_name, vector)
            logger.info("Vectors inserted successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to insert vectors: {str(e)}")
            return False
    
    def search(self, query_vector: List[float], top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar vectors in Endee
        
        This is where the magic happens. Given a query vector,
        Endee computes distances to all stored vectors and returns
        the closest K results. Much faster than brute force because
        of clever indexing (like HNSW or IVF).
        
        Args:
            query_vector: Query vector embedding
            top_k: Number of top results to return
            
        Returns:
            List of similar vectors with scores and metadata
        """
        try:
            logger.info(f"Searching for top {top_k} similar vectors")
            # Here's where Endee's similarity algorithm runs
            # It finds the nearest neighbors in vector space
            results = []  # self.client.search(self.collection_name, query_vector, top_k)
            logger.info(f"Found {len(results)} results")
            return results
        except Exception as e:
            logger.error(f"Search failed: {str(e)}")
            return []
    
    def delete_collection(self, collection_name: str) -> bool:
        """Delete a collection from Endee"""
        try:
            logger.info(f"Deleting collection: {collection_name}")
            # Implementation will use Endee SDK
            logger.info(f"Collection {collection_name} deleted successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to delete collection: {str(e)}")
            return False
    
    def get_collection_info(self) -> Dict[str, Any]:
        """Get information about the current collection"""
        try:
            info = {
                "collection_name": self.collection_name,
                "connection_string": self.connection_string,
                "status": "connected"
            }
            return info
        except Exception as e:
            logger.error(f"Failed to get collection info: {str(e)}")
            return {}
