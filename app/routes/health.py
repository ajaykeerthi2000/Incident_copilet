"""
Health check endpoint
"""

from fastapi import APIRouter, Response

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Incident Copilot"
    }


@router.get("/ready")
async def readiness_check():
    """Readiness check endpoint"""
    return {
        "ready": True,
        "service": "Incident Copilot"
    }
