"""
LangChain RAG Agent
Demonstrates vector store and retrieval chain.
"""
import os
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document

def main():
    # Create sample documents
    docs = [
        Document(page_content="Python is a high-level programming language known for its simplicity."),
        Document(page_content="Asyncio is a library to write concurrent code using async/await syntax."),
        Document(page_content="LangChain is a framework for developing LLM-powered applications.")
    ]
    
    # Create embeddings and vector store
    embeddings = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"))
    vectorstore = Chroma.from_documents(docs, embeddings)
    
    # Create LLM
    llm = ChatOpenAI(model="gpt-4-turbo-preview", api_key=os.getenv("OPENAI_API_KEY"))
    
    # Create retrieval chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever()
    )
    
    # Query
    result = qa_chain.invoke({"query": "What is Python and asyncio?"})
    print(f"Agent: {result['result']}")

if __name__ == "__main__":
    main()
