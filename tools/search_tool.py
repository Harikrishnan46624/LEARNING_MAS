from langchain.tools import tool
import requests

@tool
def web_search(query:str):

    """
    Search the web and return relevant results.
    """

    url = f"https://api.duckduckgo.com/?q={query}&format=json"

    response = requests.get(url).json()

    return response.get("Abstract","No result")