# Quick Start Guide - Endee Semantic Search

## 5-Minute Setup

### 1. Navigate to Project
```bash
cd endee_ai_project
```

### 2. Create & Activate Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy example configuration
cp .env.example .env

# Edit .env with your Endee credentials
# If using OpenAI embeddings, add your API key
```

### 5. Run Application
```bash
# Run main application
python main.py

# Or run specific module
python -m src.semantic_search
```

### 6. Run Tests (Optional)
```bash
pip install pytest
pytest tests/ -v
```

## Project Layout

```
endee_ai_project/
├── src/                          # Main source code
│   ├── semantic_search.py       # Core search engine
│   ├── vector_db.py             # Endee interface
│   ├── embeddings.py            # Embedding generation
│   ├── config.py                # Configuration
│   └── __init__.py
├── tests/                        # Test suite
│   ├── test_semantic_search.py
│   └── __init__.py
├── main.py                       # Application entry point
├── requirements.txt              # Dependencies
├── setup.py                      # Package setup
├── .env.example                  # Config template
├── .gitignore                    # Git ignore
├── README.md                     # Full documentation
└── QUICKSTART.md                 # This file
```

## Using the Semantic Search Engine

### Basic Usage
```python
from src.semantic_search import SemanticSearchEngine

# Initialize
engine = SemanticSearchEngine()

# Index documents
docs = [
    {'id': '1', 'text': 'Your document here', 'source': 'docs'}
]
engine.index_documents(docs)

# Search
results = engine.search("your search query", top_k=5)
for result in results:
    print(f"ID: {result['id']}, Score: {result['score']}")
```

## Troubleshooting

### Virtual Environment Issues
```bash
# Deactivate and recreate
deactivate
rm -rf venv  # (or rmdir /s venv on Windows)
python -m venv venv
```

### Dependency Issues
```bash
pip install --upgrade -r requirements.txt
```

### Import Errors
```bash
# Ensure you're in the project root directory
# Check that src/ has __init__.py
```

## Next Steps

1. **Configure Endee Connection**: Update .env with your Endee instance details
2. **Add Your Data**: Modify the documents in main.py or create your own
3. **Test Search**: Run the interactive search and try various queries
4. **Extend**: Add custom embedding providers, filtering, or new features

## Key Features

✅ Semantic search using vector embeddings
✅ Endee Vector Database integration
✅ OpenAI and local embedding support
✅ Batch document indexing
✅ Interactive search interface
✅ Comprehensive logging
✅ Production-ready error handling

## Support

- See README.md for full documentation
- Check src/ modules for detailed code documentation
- Refer to Endee docs: https://github.com/endee-io/endee

---

Happy searching! 🚀
