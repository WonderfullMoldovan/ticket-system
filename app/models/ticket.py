from sqlalchemy.orm import relationship, Mapped, mapped_column
from enum import Enum
from sqlalchemy import Enum as SAEnum
from app.database import Base
from sqlalchemy import ForeignKey, Integer, DateTime, Boolean, Text
from datetime import datetime, timezone

class Status(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Ticket(Base):
    __tablename__ = "tickets"

    passive_deletes = True
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    description:Mapped[str] = mapped_column(Text, nullable=True)
    status: Mapped[Status] = mapped_column(SAEnum(Status), default=Status.OPEN, nullable=False)
    priority: Mapped[Priority] = mapped_column(SAEnum(Priority), default=Priority.MEDIUM, nullable=False)
    date_created: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    created_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    user: Mapped["User"] = relationship("User", back_populates="created_tickets") # type: ignore
    responsible: Mapped["Responsible"] = relationship("Responsible", back_populates="ticket", uselist=False, cascade="all, delete-orphan") # type: ignore
    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="ticket") # type: ignore

    passive_deletes = True
    
