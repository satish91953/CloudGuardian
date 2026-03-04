"""
Incident database model
"""
from sqlalchemy import Column, String, Text, JSON, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.db.base import Base, TimestampMixin


class IncidentStatus(str, enum.Enum):
    """Incident status"""
    OPEN = "open"
    INVESTIGATING = "investigating"
    RESOLVED = "resolved"
    CLOSED = "closed"


class Incident(Base, TimestampMixin):
    """Incident model"""
    __tablename__ = "incidents"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(SQLEnum(IncidentStatus), default=IncidentStatus.OPEN, nullable=False)
    severity = Column(String(50), nullable=True)
    source = Column(String(100), nullable=True)  # e.g., "prometheus", "cloudwatch"
    incident_metadata = Column("metadata", JSON, default={}, nullable=False)  # Using "metadata" as column name but "incident_metadata" as attribute
    rca = Column(Text, nullable=True)  # Root cause analysis
    resolution = Column(Text, nullable=True)
    
    def __repr__(self) -> str:
        return f"<Incident(title={self.title}, status={self.status})>"

