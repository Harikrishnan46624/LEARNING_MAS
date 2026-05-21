from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
import os 

from config.settings import OPENAI_API_KEY
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

embeddings = OpenAIEmbeddings()

# Initialize the vectorstore
# Note: In modern LangChain, Chroma persists automatically.
vectorstore = Chroma(
    collection_name="knowledge_base",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Create the retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

print("Vectorstore and retriever initialized successfully.")