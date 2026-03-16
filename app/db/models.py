from sqlalchemy import Column, Integer, String, Text, Float, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector

from app.db.database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(String, unique=True, index=True)
    short_description = Column(Text)
    description = Column(Text)
    category = Column(String)
    priority = Column(Integer)
    cmdb_ci = Column(String)
    state = Column(String)
    opened_at = Column(TIMESTAMP)
    resolved_at = Column(TIMESTAMP)
    sys_updated_on = Column(TIMESTAMP)

    embeddings = relationship("IncidentEmbedding", back_populates="incident")


class IncidentEmbedding(Base):
    __tablename__ = "incident_embeddings"

    id = Column(Integer, primary_key=True)
    incident_id = Column(Integer, ForeignKey("incidents.id"))
    embedding = Column(Vector(384))
    model_name = Column(String)
    created_at = Column(TIMESTAMP, server_default=func.now())

    incident = relationship("Incident", back_populates="embeddings")


# Historical Root Cause Table
class IncidentResolution(Base):
    __tablename__ = "incident_resolutions"

    id = Column(Integer, primary_key=True)
    incident_number = Column(String, index=True)
    root_cause = Column(Text)
    resolution = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())


# Logs Table
class SystemLog(Base):
    __tablename__ = "system_logs"

    id = Column(Integer, primary_key=True)
    ci_name = Column(String, index=True)
    log_level = Column(String)
    log_message = Column(Text)
    timestamp = Column(TIMESTAMP, server_default=func.now())


# Metrics Table
class SystemMetric(Base):
    __tablename__ = "system_metrics"

    id = Column(Integer, primary_key=True)
    ci_name = Column(String, index=True)
    cpu_usage = Column(Float)
    memory_usage = Column(Float)
    db_connections = Column(Integer)
    error_rate = Column(Float)
    timestamp = Column(TIMESTAMP, server_default=func.now())


#CMDB to text valued CI maping Table
#Example:
# sys_id	                        ci_name
# 109562a3c611227500a7b7ff98cc0dc7	email-server
class ConfigurationItem(Base):
    __tablename__ = "configuration_items"

    sys_id = Column(String, primary_key=True, index=True)
    ci_name = Column(String, index=True)