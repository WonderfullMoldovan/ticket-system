from fastapi import FastAPI
from app.config import settings
from app.routers import user, ticket, responsible, comment, team, auth

app = FastAPI(title=settings.app_name)

app.include_router(user.router)
app.include_router(ticket.router)
app.include_router(responsible.router)
app.include_router(comment.router)
app.include_router(team.router)
app.include_router(auth.router)
