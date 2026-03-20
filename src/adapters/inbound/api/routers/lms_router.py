from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from src.infrastructure.di_container import build_container
from src.infrastructure.security import get_current_user

router = APIRouter(prefix="/lms", tags=["lms"])

@router.get("/roles")
def list_roles(
    current_user: Annotated[str, Depends(get_current_user)],
    container: dict[str, object] = Depends(build_container)
):
    repo = container["lms_repo"]
    return repo.list_roles()

@router.get("/courses")
def list_courses(
    current_user: Annotated[str, Depends(get_current_user)],
    container: dict[str, object] = Depends(build_container)
):
    repo = container["lms_repo"]
    return repo.list_courses()

@router.get("/recommendations/{role_id}")
def get_recommendations(
    role_id: UUID,
    current_user: Annotated[str, Depends(get_current_user)],
    container: dict[str, object] = Depends(build_container)
):
    use_case = container["recommend_reskilling"]
    return use_case.execute(role_id)

@router.get("/prioritize-training")
def prioritize_training(
    current_user: Annotated[str, Depends(get_current_user)],
    container: dict[str, object] = Depends(build_container)
):
    use_case = container["prioritize_training"]
    return use_case.execute()
