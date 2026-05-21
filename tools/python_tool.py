from langchain.tools import tool
import pandas as pd

@tool
def run_python(code:str):
    """
    Execute Python code and return the output.
    """

    local_vars = {}

    exec(code,{},local_vars)

    return str(local_vars)