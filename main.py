#!/usr/bin/env python
"""
Main entry point for Endee Semantic Search Application

This is an interactive CLI tool that lets you:
1. Load demo documents
2. See the semantic search engine in action
3. Try searches with natural language queries

Run with: python main.py
"""

import logging
import sys
from src.semantic_search import SemanticSearchEngine
from src.config import AppConfig

# Configure logging - shows what's happening inside the app
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def setup_demo_data(engine: SemanticSearchEngine):
    """Setup demo documents for testing
    
    Loads some sample documents so you can immediately test semantic
    search without needing to feed in your own data. Good for demos
    and understanding how the system works.
    """
    demo_docs = [
        {
            'id': 'endee_1',
            'text': 'Endee Engineers manufactures advanced gas monitoring and analytical instruments for industrial safety',
            'source': 'company_overview'
        },
        {
            'id': 'endee_2',
            'text': 'Our gas monitors detect harmful gases in industrial environments ensuring worker safety and environmental compliance',
            'source': 'products'
        },
        {
            'id': 'endee_3',
            'text': 'Dew point analyzers measure moisture levels in gases essential for petrochemical and manufacturing industries',
            'source': 'products'
        },
        {
            'id': 'endee_4',
            'text': 'Thermography services use thermal imaging to detect temperature variations and equipment faults',
            'source': 'services'
        },
        {
            'id': 'tech_1',
            'text': 'Vector databases like Endee enable semantic search through high-dimensional vector similarity',
            'source': 'technology'
        },
        {
            'id': 'tech_2',
            'text': 'RAG pipelines retrieve relevant context from vector databases to augment language model responses',
            'source': 'technology'
        },
        {
            'id': 'tech_3',
            'text': 'Semantic search finds documents based on meaning rather than keywords using embeddings',
            'source': 'technology'
        },
    ]
    
    logger.info("Indexing demo documents...")
    # Convert all documents to vectors and store in Endee
    success = engine.index_documents(demo_docs)
    
    if success:
        logger.info(f"Successfully indexed {len(demo_docs)} demo documents")
    else:
        logger.warning("Failed to index demo documents")
    
    return success


def run_interactive_search(engine: SemanticSearchEngine):
    """Run interactive search loop
    
    This is where the user gets to play with the search engine.
    They type natural language queries, and the engine returns
    relevant documents sorted by semantic similarity.
    """
    logger.info("Starting interactive search mode. Type 'quit' to exit.")
    
    while True:
        try:
            query = input("\nEnter search query: ").strip()
            
            # Check if user wants to exit
            if query.lower() in ['quit', 'exit', 'q']:
                logger.info("Exiting search mode")
                break
            
            # Reject empty queries
            if not query:
                logger.warning("Empty query, please try again")
                continue
            
            # Perform semantic search on the query
            results = engine.search(query, top_k=3)
            
            if not results:
                print("No results found for your query.")
            else:
                print(f"\n--- Search Results for: '{query}' ---")
                for i, result in enumerate(results, 1):
                    print(f"\n{i}. Document ID: {result.get('id', 'N/A')}")
                    print(f"   Score: {result.get('score', 'N/A')}")
                    if 'metadata' in result and 'text' in result['metadata']:
                        print(f"   Text: {result['metadata']['text'][:100]}...")
        
        except KeyboardInterrupt:
            logger.info("\nSearch interrupted by user")
            break
        except Exception as e:
            logger.error(f"Error during search: {str(e)}")


def main():
    """Main application entry point
    
    Orchestrates the startup sequence:
    1. Show welcome banner
    2. Initialize the engine
    3. Load demo data
    4. Start interactive search
    5. Show final stats
    """
    try:
        # Display header
        config = AppConfig()
        print(f"\n{'='*60}")
        print(f"  {config.APP_NAME.upper()}")
        print(f"  Version: {config.VERSION}")
        print(f"  Powered by Endee Vector Database")
        print(f"{'='*60}\n")
        
        # Initialize engine
        logger.info("Initializing Semantic Search Engine...")
        engine = SemanticSearchEngine()
        
        # Display status
        status = engine.get_status()
        logger.info(f"Engine Status: {status['status']}")
        logger.info(f"Embedding Provider: {status['embedding_provider']}")
        
        # Setup demo data
        if setup_demo_data(engine):
            # Run interactive search
            run_interactive_search(engine)
        else:
            logger.error("Failed to setup demo data")
        
        # Final status
        final_status = engine.get_status()
        print(f"\n--- Final Status ---")
        print(f"Total Indexed Documents: {final_status['indexed_documents']}")
        print(f"Application Version: {final_status['version']}")
        print(f"\nThank you for using {config.APP_NAME}!")
        
    except Exception as e:
        logger.error(f"Application error: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
