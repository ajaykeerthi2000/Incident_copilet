"""
Agent-related Pydantic schemas
"""

from pydantic import BaseModel
from typing import Dict, Any, Optional


class AgentRequest(BaseModel):
    """Schema for agent execution request"""
    agent_name: str
    parameters: Dict[str, Any]
    timeout: Optional[int] = 30


class AgentResponse(BaseModel):
    """Schema for agent execution response"""
    status: str
    result: Dict[str, Any]
    execution_time: float
