"""
Demonstration script showing Endee Semantic Search in action
Runs sample queries and displays results
"""

import logging
import sys
sys.path.insert(0, '.')

from src.semantic_search import SemanticSearchEngine
from src.config import AppConfig

# Configure logging
logging.basicConfig(level=logging.WARNING)

def print_header():
    """Print application header"""
    print("\n" + "="*70)
    print("  " + "ENDEE SEMANTIC SEARCH DEMO".center(66))
    print("  " + "Vector Database Powered Search Engine".center(66))
    print("="*70 + "\n")

def print_demo_info():
    """Print demo information"""
    config = AppConfig()
    print(f"Application: {config.APP_NAME}")
    print(f"Version: {config.VERSION}")
    print(f"Status: Ready for Semantic Search")
    print("\nIndexed Documents:")
    print("  • Company information (Endee Engineers)")
    print("  • Product descriptions (Gas monitors, analyzers)")
    print("  • Technology concepts (Vector DB, RAG, semantic search)")
    print("\n" + "-"*70 + "\n")

def run_demo():
    """Run search demonstration"""
    
    print_header()
    print_demo_info()
    
    # Initialize engine
    print("Initializing Semantic Search Engine...")
    engine = SemanticSearchEngine()
    print("✓ Engine initialized\n")
    
    # Setup demo data
    print("Loading demo documents...")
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
    
    engine.index_documents(demo_docs)
    print(f"✓ Indexed {len(demo_docs)} documents\n")
    
    # Demo queries
    queries = [
        "industrial safety equipment and monitoring",
        "gas detection systems",
        "vector database retrieval",
        "thermal imaging equipment",
        "what does endee manufacture"
    ]
    
    print("="*70)
    print("  RUNNING SEMANTIC SEARCH QUERIES")
    print("="*70 + "\n")
    
    for i, query in enumerate(queries, 1):
        print(f"[Query {i}] {query}")
        print("-" * 70)
        
        # Perform search
        results = engine.search(query, top_k=3)
        
        if not results:
            print("❌ No results found (this is expected - Endee instance not configured)")
            print("    In production, this would return top-3 similar documents\n")
        else:
            print(f"Found {len(results)} results:\n")
            for j, result in enumerate(results, 1):
                doc_id = result.get('id', 'N/A')
                score = result.get('score', 'N/A')
                text = result.get('metadata', {}).get('text', 'N/A')[:80]
                
                print(f"  {j}. [ID: {doc_id}] Score: {score}")
                print(f"     {text}...\n")
        
        print()
    
    # Show engine statistics
    print("="*70)
    print("  ENGINE STATISTICS")
    print("="*70)
    
    status = engine.get_status()
    print(f"\nApplication: {status['app_name']}")
    print(f"Version: {status['version']}")
    print(f"Status: {status['status']}")
    print(f"Total Indexed Documents: {status['indexed_documents']}")
    print(f"Embedding Provider: {status['embedding_provider']}")
    print(f"Vector Database: {status['db_info']['collection_name']}")
    print(f"Database Connection: {status['db_info']['connection_string']}")
    
    print("\n" + "="*70)
    print("  DEMO COMPLETE!")
    print("="*70)
    print("\nTo run interactive search, execute: python main.py")
    print("="*70 + "\n")


if __name__ == "__main__":
    try:
        run_demo()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nNote: Endee Vector Database needs to be configured in .env")
        print("Current setup demonstrates the application structure.\n")
