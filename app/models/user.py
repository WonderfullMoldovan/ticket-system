from sqlalchemy.orm import relationship, Mapped, mapped_column
from app.database import Base
from sqlalchemy import Integer, DateTime, Boolean, Text
from datetime import datetime, timezone


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement=True)
    name: Mapped[str] = mapped_column(Text, nullable = False)
    email: Mapped[str] = mapped_column(Text, nullable = False, unique = True)
    hashed_password: Mapped[str] = mapped_column(Text, nullable = False)
    date_created: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default = lambda:datetime.now(timezone.utc)
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default = True)

    created_tickets: Mapped[list["Ticket"]] = relationship("Ticket", back_populates="user") # type: ignore
    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="user") #type: ignore
    responsibles: Mapped[list["Responsible"]] = relationship("Responsible", back_populates="user") # type: ignore
    # Member of teams
    teams: Mapped[list["Team"]] = relationship("Team", secondary="user_team", back_populates="members") #type:ignore
    # Creator of teams
    teams_created:Mapped[list["Team"]] = relationship("Team", back_populates="creator") # type: ignore
