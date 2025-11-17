"""
LlamaIndex RAG Agent
Demonstrates document indexing and retrieval-augmented generation.
"""
import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from pathlib import Path

def main():
    # Configure LlamaIndex
    Settings.llm = OpenAI(model="gpt-4-turbo-preview", api_key=os.getenv("OPENAI_API_KEY"))
    Settings.embed_model = OpenAIEmbedding(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Create sample documents
    docs_dir = Path("./sample_docs")
    docs_dir.mkdir(exist_ok=True)
    
    (docs_dir / "doc1.txt").write_text(
        "Python is a high-level programming language known for its simplicity and readability. "
        "It supports multiple programming paradigms including procedural, object-oriented, and functional programming."
    )
    
    (docs_dir / "doc2.txt").write_text(
        "Asyncio is a library to write concurrent code using the async/await syntax. "
        "It is used as a foundation for multiple Python asynchronous frameworks."
    )
    
    # Load documents and create index
    documents = SimpleDirectoryReader(str(docs_dir)).load_data()
    index = VectorStoreIndex.from_documents(documents)
    
    # Create query engine
    query_engine = index.as_query_engine()
    
    # Query the knowledge base
    response = query_engine.query("What is Python and what is asyncio?")
    print(f"Agent: {response}")
    
    # Cleanup
    import shutil
    shutil.rmtree(docs_dir)

if __name__ == "__main__":
    main()
