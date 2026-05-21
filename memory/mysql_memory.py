from sqlalchemy import create_engine, text
from config.settings import MYSQL_URI

engine = create_engine(MYSQL_URI)


def save_message(session_id, role, message):

    with engine.connect() as conn:

        query = text("""
        INSERT INTO conversation_history
        (session_id, role, message)
        VALUES (:session_id, :role, :message)
        """)

        conn.execute(query,{
            "session_id": session_id,
            "role": role,
            "message": message
        })

        conn.commit()