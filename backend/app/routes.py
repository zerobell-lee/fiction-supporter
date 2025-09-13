from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from . import schemas, services
from .database import get_db

router = APIRouter()

# For MVP, we'll use a simple user system - just create a default user
DEFAULT_USER_ID = "default-user"

def get_or_create_default_user(db: Session = Depends(get_db)) -> str:
    """Get or create a default user for MVP"""
    user = services.UserService.get_user_by_username(db, "default")
    if not user:
        user_create = schemas.UserCreate(
            username="default",
            email="default@example.com"
        )
        user = services.UserService.create_user(db, user_create)
    return user.id

# Scene endpoints
@router.post("/scenes", response_model=schemas.SceneResponse)
async def create_scene(
    scene: schemas.SceneCreate,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_or_create_default_user)
):
    """Create a new scene"""
    return services.SceneService.create_scene(db, scene, user_id)

@router.get("/scenes", response_model=schemas.SceneListResponse)
async def get_scenes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    user_id: str = Depends(get_or_create_default_user)
):
    """Get all scenes for the user"""
    scenes = services.SceneService.get_scenes_by_user(db, user_id, skip, limit)
    total = services.SceneService.count_scenes_by_user(db, user_id)
    return schemas.SceneListResponse(scenes=scenes, total=total)

@router.get("/scenes/{scene_id}", response_model=schemas.SceneResponse)
async def get_scene(
    scene_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_or_create_default_user)
):
    """Get a specific scene"""
    scene = services.SceneService.get_scene_by_id(db, scene_id, user_id)
    if not scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    return scene

@router.put("/scenes/{scene_id}", response_model=schemas.SceneResponse)
async def update_scene(
    scene_id: str,
    scene_update: schemas.SceneUpdate,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_or_create_default_user)
):
    """Update a scene"""
    scene = services.SceneService.update_scene(db, scene_id, user_id, scene_update)
    if not scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    return scene

@router.delete("/scenes/{scene_id}")
async def delete_scene(
    scene_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_or_create_default_user)
):
    """Delete a scene"""
    success = services.SceneService.delete_scene(db, scene_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Scene not found")
    return {"message": "Scene deleted successfully"}