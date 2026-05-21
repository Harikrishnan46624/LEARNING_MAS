from langchain.tools import tool
from sqlalchemy import create_engine, text
from config.settings import MYSQL_URI

engine = create_engine(MYSQL_URI)

@tool
def query_database(query: str):
    """
    Execute a SQL query on the MySQL database and return the results.
    """

    with engine.connect() as conn:
        result = conn.execute(text(query))
        rows = result.fetchall()

    return str(rows)