"""
FastAPI Application Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
#from app.config.settings import settings
from app.routes import health, agents

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.incident_service import create_incident
from app.services.ingestion_service import ingest_incidents
from app.services.embedding_service import embed_all_incidents


app = FastAPI()

# Initialize FastAPI app
app = FastAPI(
    title="Incident Copilot",
    description="FastAPI backend for agentic flow",
    version="0.1.0"
)

# Add CORS middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=settings.CORS_ORIGINS,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# Include routers
app.include_router(health.router, tags=["health"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Incident Copilot Backend", "version": "0.1.0"}




@app.post("/incident")
def add_incident(payload: dict, db: Session = Depends(get_db)):
    incident = create_incident(db, payload)
    return {"message": "incident created", "incident_id": incident.id}



@app.post("/sync-servicenow")
def sync_servicenow():
    ingest_incidents()
    return {"message": "ServiceNow sync completed"}

@app.post("/generate-embeddings")
def generate_embeddings():
    embed_all_incidents()
    return {"message": "Embeddings generated"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
