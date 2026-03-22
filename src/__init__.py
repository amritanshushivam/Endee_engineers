"""
Endee Semantic Search - AI/ML Application
Using Endee Vector Database for semantic search and RAG
"""

__version__ = "1.0.0"
__author__ = "Endee Engineers Trainee"

from .semantic_search import SemanticSearchEngine
from .vector_db import VectorDatabase
from .embeddings import EmbeddingGenerator

__all__ = [
    'SemanticSearchEngine',
    'VectorDatabase',
    'EmbeddingGenerator',
]
