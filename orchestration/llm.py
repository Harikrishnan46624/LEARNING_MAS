from langchain_openai import ChatOpenAI
import os 

from config.settings import OPENAI_API_KEY
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

llm = ChatOpenAI(
    model="gpt-4o-mini"
)