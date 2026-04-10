from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.database import Base

class Comment(Base):
    __tablename__ = "comments"

    id:Mapped[int] = mapped_column(Integer,primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    ticket_id: Mapped[int] = mapped_column(Integer, ForeignKey("tickets.id", ondelete="CASCADE"))
    comment:Mapped[str] = mapped_column(Text, nullable=False )
    
    date_created: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc))
    
    user: Mapped["User"] = relationship("User", back_populates="comments") # type: ignore
    ticket: Mapped["Ticket"] = relationship("Ticket", back_populates="comments")        # type: ignore




