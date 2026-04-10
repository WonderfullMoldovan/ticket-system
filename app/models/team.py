from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from sqlalchemy import Integer, Text, ForeignKey




class Team(Base):
    __tablename__ = "teams"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    
    created_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    # Users in the team
    members: Mapped[list["User"]] = relationship("User", secondary="user_team", back_populates="teams") # type: ignore
    
    responsibles: Mapped[list["Responsible"]] = relationship("Responsible", back_populates="team") # type: ignore
    # Creator of the team
    creator: Mapped["User"] = relationship("User", back_populates="teams_created") # type: ignore