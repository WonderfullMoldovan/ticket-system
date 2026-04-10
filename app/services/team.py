from fastapi import HTTPException
from sqlalchemy import select
from app.models.team import Team
from app.models.user import User
from typing import Sequence

class TeamService:
    def __init__(self, db_session):
        self.db_session = db_session

    async def _get_team_as_owner(self, team_id:int, current_user_id:int)->User:
        result = await self.db_session.execute(select(Team).Where(Team.id == team_id))
        team = result.scalar_one_or_none()
        if not team:
            raise HTTPException(status_code = 404, detail="Team not found")
        if Team.created_by != current_user_id:
            raise HTTPException(status_code= 403, detail = "No permission!")
        return team

    # Add methods for creating, updating, retrieving, and deleting teams here

    async def create_team(self, name: str, current_user_id: int, user_ids: Sequence[int] | None = None):
        """Create a new team"""
        # normalize the users list
        users_ids_set = set(user_ids or [])
        # Ensure the creator is in the team
        users_ids_set.add(current_user_id)
        # Fetch the user objects for the provided user IDs
        result = await self.db_session.execute(select(User).where(User.id.in_(users_ids_set)))
        users = result.scalars().all()

        # validate that all provided user IDs exist
        found_ids = {user.id for user in users}
        missing_ids = users_ids_set - found_ids
        if missing_ids:
            raise HTTPException(status_code=400, detail=f"Users with IDs {missing_ids} not found")
        # Create the team with the associated users
        team = Team(
            name=name,
            created_by=current_user_id,
            users=users
        )
        self.db_session.add(team)
        try:
            await self.db_session.commit()
        except Exception as e:
            await self.db_session.rollback()
            raise HTTPException(status_code=500, detail="Failed to create team") from e
        await self.db_session.refresh(team)
        return team
    
    async def get_team_by_id(self, team_id: int, current_user_id: int) -> Team:
        """Get a team by ID"""
        result = await self.db_session.execute(select(Team).where(Team.id == team_id, Team.users.any(User.id == current_user_id)))

        team = result.scalar_one_or_none()
        if not team:
            raise HTTPException(status_code=404, detail="Team not found")
        return team

    

    async def delete_team(self, team_id: int, current_user_id: int):
        """Delete a team"""
        team = self._get_team_as_owner(team_id, current_user_id)
        
        await self.db_session.delete(team)
        try:
            await self.db_session.commit()
        except Exception as e:
            await self.db_session.rollback()
            raise HTTPException(status_code = 500, detail = "Failed to delete Team")
    
    async def add_list_users_to_team(self, team_id: int, user_ids: Sequence[int], current_user_id:int):
        """Add a list of users to a team"""
        if not user_ids:
            raise HTTPException(status_code = 400, detail="User list is empty")
        team = self._get_team_as_owner(team_id, current_user_id)
        user_ids_set = set(user_ids or [])
        result = await self.db_session.execute(select(User).where(User.id.in_(user_ids_set)))
        users = result.scalars().all()

        found_ids={u.id for u in users}
        missing_ids = user_ids_set - found_ids
        if missing_ids:
            raise HTTPException(status_code = 400, detail = f"Users with IDs {missing_ids} not found")
        
        team.users.extend(users)
        try:
            await self.db_session.commit()
        except Exception as e :
            await self.db_session.rollback()
            raise HTTPException(status_code = 500, detail = "Failed to create team")
        await self.db_session.refresh(team)
        return team
        

    async def remove_list_users_from_team(self, team_id: int, user_ids: Sequence[int],current_user_id : int):
        """Remove a list of users from a team"""
        team = self._get_team_as_owner(team_id, current_user_id)
        team.users = [u for u in team.users if u.id not in set(user_ids)]
        
        await self.db_session.commit()

    async def update_team(self, team_id: int, name: str, current_user_id: int):
        """Update a team"""
        team = self._get_team_as_owner(team_id,  current_user_id)
        team.name = name
        await self.db_session.commit()
        await self.db_session.refresh(team)
        return team