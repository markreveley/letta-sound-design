# Architecture 5: Advanced RAG Agent

Agent with Retrieval-Augmented Generation for knowledge-based tasks.

## Concept

This architecture demonstrates:
1. Document ingestion and indexing
2. Vector embeddings and similarity search
3. Context retrieval for grounding responses
4. Combining retrieval with generation

## Components

- **Vector Database**: ChromaDB, Pinecone, or Weaviate
- **Embeddings**: OpenAI, HuggingFace
- **Retriever**: Semantic search
- **Agent**: LLM with retrieved context

## Learning Objectives

- Understand RAG architecture
- Compare indexing strategies
- Learn retrieval patterns
- Explore vector databases

## Frameworks Best Suited for RAG

- **LlamaIndex**: Purpose-built for RAG
- **LangChain**: Comprehensive RAG support
- **Letta**: Built-in archival memory
- **Baseline**: Manual implementation for learning

## Running Examples

```bash
python llamaindex/rag_agent.py
python langchain/rag_agent.py
python letta/rag_agent.py
```

## Use Cases

- Documentation Q&A
- Knowledge base search
- Research assistance
- Code documentation
