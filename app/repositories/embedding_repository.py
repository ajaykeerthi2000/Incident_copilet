from app.db.models import IncidentEmbedding
from sqlalchemy.orm import Session

def store_embedding(db: Session, incident_id: int, vector):
    record = IncidentEmbedding(
        incident_id=incident_id,
        embedding=vector,
        model_name="MiniLM"
    )

    db.add(record)
    db.commit()