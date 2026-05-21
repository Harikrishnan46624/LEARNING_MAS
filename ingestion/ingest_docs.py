import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from memory.chroma_store import vectorstore

def ingest_documents(docs_directory: str = "docs"):
    """
    Loads text files, splits them into chunks, and stores them in ChromaDB.
    """
    if not os.path.exists(docs_directory):
        print(f"Error: The directory '{docs_directory}' was not found.")
        return

    print(f"Starting ingestion from: {docs_directory}...")

    # 1. Load documents 
    # Using TextLoader specifically for .txt files is faster and more reliable
    loader = DirectoryLoader(
        docs_directory,
        glob="**/*.txt",
        loader_cls=TextLoader,
        show_progress=True
    )

    documents = loader.load()
    
    if not documents:
        print("No documents found to process.")
        return

    # 2. Split documents into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    docs = splitter.split_documents(documents)

    # 3. Store in Chroma vector DB
    print(f"Adding {len(docs)} chunks to the vector store...")
    vectorstore.add_documents(docs)
    
    # Note: .persist() is no longer required in modern Chroma/LangChain 
    # but kept here if your specific setup still relies on it.
    if hasattr(vectorstore, 'persist'):
        vectorstore.persist()

    print(f"Successfully ingested {len(docs)} document chunks into ChromaDB.")
    return docs

# To run the function:
# if __name__ == "__main__":
#     ingest_documents("docs")