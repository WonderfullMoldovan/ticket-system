from fastapi import APIRouter, Depends
from app.dependencies import get_team_service,get_current_user
from app.services.team import TeamService
from app.schemas.team import TeamCreate, TeamResponse, TeamUpdate, TeamAddUsers
from app.models.user import User
router = APIRouter(
    prefix="/team",
    tags = ["team"]
)

@router.post("/{}", response_model=TeamResponse)
async def create_team(data:TeamCreate, current_user =  Depends(get_current_user), service:TeamService = Depends(get_team_service)):
    return await service.create_team(data.name, current_user.id, data.user_ids)

@router.get("/{team_id}", response_model=list[TeamResponse])
async def get_team(team_id:int, service: TeamService = Depends(get_team_service), current_user:User = Depends(get_current_user)):
    return await service.get_team_by_id(team_id, current_user.id)

@router.patch("/{team_id}", response_model=TeamUpdate)
async def update_team(data:TeamCreate, service: TeamService = Depends(get_team_service), current_user: User = Depends(get_current_user)):
    return await service.update_team(data.id,data.name,current_user.id)

@router.delete("/{team_id}")
async def delete_team(team_id:int , service: TeamService = Depends(get_team_service),current_user: User = Depends(get_current_user)):
    return await service.delete_team(team_id, current_user.id)


@router.post("/{team_id}/users", response_model=TeamResponse)
async def add_users_to_team(

    team_id:int,
    data: TeamAddUsers,
    current_user : User = Depends(get_current_user),
    service : TeamService = Depends(get_team_service)
):
    return await service.add_list_users_to_team(team_id,data.user_ids,current_user.id)

@router.delete("/{itemm_id/users}")
async def remove_users_from_team(
    team_id:int,
    data: TeamAddUsers,
    current_user : User = Depends(get_current_user),
    service : TeamService = Depends(get_team_service)
):
    return await service.remove_list_users_from_team(team_id, data.user_ids, current_user.id)



