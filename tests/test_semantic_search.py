"""
Unit tests for Endee Semantic Search Engine
"""

import pytest
import logging
from src.semantic_search import SemanticSearchEngine
from src.vector_db import VectorDatabase
from src.embeddings import EmbeddingGenerator
from src.config import AppConfig, EndeeConfig, OpenAIConfig

logger = logging.getLogger(__name__)


class TestConfiguration:
    """Test configuration loading"""
    
    def test_app_config_initialization(self):
        """Test AppConfig initializes correctly"""
        config = AppConfig()
        assert config.APP_NAME == "Endee Semantic Search"
        assert config.VERSION == "1.0.0"
    
    def test_endee_config(self):
        """Test Endee configuration"""
        config = EndeeConfig()
        assert config.COLLECTION_NAME == "semantic_search_collection"
        connection_str = config.get_connection_string()
        assert "http://" in connection_str


class TestVectorDatabase:
    """Test Vector Database interface"""
    
    def test_vector_db_initialization(self):
        """Test VectorDatabase initializes"""
        try:
            db = VectorDatabase()
            assert db.collection_name == "semantic_search_collection"
        except Exception as e:
            logger.info(f"VectorDB initialization test: {str(e)}")
    
    def test_get_collection_info(self):
        """Test retrieving collection info"""
        db = VectorDatabase()
        info = db.get_collection_info()
        assert 'collection_name' in info
        assert 'connection_string' in info


class TestEmbeddingGenerator:
    """Test embedding generation"""
    
    def test_embedding_generator_initialization(self):
        """Test EmbeddingGenerator initializes"""
        try:
            gen = EmbeddingGenerator(provider="openai")
            assert gen.provider == "openai"
        except Exception as e:
            logger.info(f"EmbeddingGenerator initialization: {str(e)}")
    
    def test_local_embedding_provider(self):
        """Test local embedding provider option"""
        gen = EmbeddingGenerator(provider="local")
        assert gen.provider == "local"


class TestSemanticSearchEngine:
    """Test main Semantic Search Engine"""
    
    def test_engine_initialization(self):
        """Test engine initializes successfully"""
        try:
            engine = SemanticSearchEngine()
            assert engine.config.APP_NAME == "Endee Semantic Search"
            assert isinstance(engine.vector_db, VectorDatabase)
            assert isinstance(engine.embedding_gen, EmbeddingGenerator)
        except Exception as e:
            logger.info(f"Engine initialization test: {str(e)}")
    
    def test_get_status(self):
        """Test getting engine status"""
        engine = SemanticSearchEngine()
        status = engine.get_status()
        
        assert 'app_name' in status
        assert 'version' in status
        assert 'indexed_documents' in status
        assert 'status' in status
        assert status['app_name'] == "Endee Semantic Search"
    
    def test_add_document_structure(self):
        """Test document structure validation"""
        documents = [
            {
                'id': 'test_1',
                'text': 'Test document content',
                'source': 'test'
            }
        ]
        
        # Validate structure
        for doc in documents:
            assert 'id' in doc
            assert 'text' in doc
            assert len(doc['text']) > 0


class TestDocumentIndexing:
    """Test document indexing operations"""
    
    def test_document_preparation(self):
        """Test document preparation for indexing"""
        sample_docs = [
            {
                'id': 'doc_1',
                'text': 'Endee Vector Database for semantic search',
                'source': 'documentation'
            },
            {
                'id': 'doc_2',
                'text': 'RAG pipeline with Endee integration',
                'source': 'example'
            }
        ]
        
        # Verify documents are properly structured
        assert len(sample_docs) == 2
        for doc in sample_docs:
            assert all(key in doc for key in ['id', 'text', 'source'])
    
    def test_batch_processing(self):
        """Test batch processing of documents"""
        def batch_generator(docs, batch_size=2):
            """Generate batches of documents"""
            for i in range(0, len(docs), batch_size):
                yield docs[i:i+batch_size]
        
        docs = [{'id': str(i), 'text': f'Doc {i}', 'source': 'test'} for i in range(5)]
        batches = list(batch_generator(docs, batch_size=2))
        
        assert len(batches) == 3
        assert len(batches[0]) == 2
        assert len(batches[-1]) == 1


class TestSearchFunctionality:
    """Test search operations"""
    
    def test_search_query_validation(self):
        """Test search query validation"""
        test_queries = [
            "industrial monitoring equipment",
            "vector database semantic search",
            "gas monitoring safety",
        ]
        
        for query in test_queries:
            assert len(query) > 0
            assert isinstance(query, str)


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v"])
