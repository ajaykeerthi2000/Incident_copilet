from app.ai.embedding_generator import generate_embedding
from app.repositories.embedding_repository import store_embedding
from app.db.database import db_session
from app.db.models import Incident
from app.core.logger import logger


def run_embedding_pipeline():
    """
    Generate embeddings for CLOSED incidents only.
    These embeddings form the knowledge base for RAG retrieval.
    """

    with db_session() as db:

        incidents = (
            db.query(Incident)
            .filter(Incident.state.in_(["6", "7"]))  # Resolved / Closed
            .all()
        )

        logger.info(f"Embedding pipeline started. Found {len(incidents)} closed incidents.")

        for inc in incidents:

            try:

                text = f"{inc.short_description} {inc.description or ''}"

                vector = generate_embedding(text)

                store_embedding(db, inc.id, vector)

                logger.info(f"Embedding stored for incident {inc.number}")

            except Exception:
                logger.exception(f"Embedding failed for incident {inc.number}")