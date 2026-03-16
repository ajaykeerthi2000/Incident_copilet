from sqlalchemy import text
from app.db.database import db_session
from app.ai.embedding_generator import generate_embedding


def retrieve_similar_incidents(incident_text: str, top_k: int = 3):

    query_vector = generate_embedding(incident_text)

    vector_str = "[" + ",".join(map(str, query_vector)) + "]"

    sql = text("""
        SELECT i.number, i.short_description, r.root_cause, r.resolution
        FROM incident_embeddings e
        JOIN incidents i ON e.incident_id = i.id
        LEFT JOIN incident_resolutions r ON i.number = r.incident_number
        ORDER BY e.embedding <-> CAST(:query_vector AS vector)
        LIMIT :top_k
    """)

    with db_session() as db:
        results = db.execute(sql, {
            "query_vector": vector_str,
            "top_k": top_k
        }).fetchall()

    return [dict(row._mapping) for row in results]