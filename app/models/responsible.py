from app.database import Base
from sqlalchemy import ForeignKey, Integer, CheckConstraint
from sqlalchemy.orm import Mapped, relationship, mapped_column


class Responsible(Base):
    __tablename__ = "responsibles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ticket_id: Mapped[int] = mapped_column(Integer, ForeignKey("tickets.id", ondelete="CASCADE"), nullable=False, unique=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=True)
    team_id: Mapped[int] = mapped_column(Integer, ForeignKey("teams.id", ondelete="CASCADE"), nullable=True)
    
    
    __table_args__ = (
        CheckConstraint(
            "(user_id IS NOT NULL AND team_id IS NULL) OR (user_id IS NULL AND team_id IS NOT NULL)",
            name="check_user_or_team",
        ),
    )


    ticket: Mapped["Ticket"] = relationship("Ticket", back_populates="responsible") # type: ignore
    user: Mapped["User"] = relationship("User", back_populates="responsibles") # type: ignore
    team: Mapped["Team"] = relationship("Team", back_populates="responsibles")  # type: ignore
