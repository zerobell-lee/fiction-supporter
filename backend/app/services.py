from sqlalchemy.orm import Session
from typing import List, Optional
from . import models, schemas

class UserService:
    @staticmethod
    def create_user(db: Session, user: schemas.UserCreate) -> models.User:
        db_user = models.User(
            username=user.username,
            email=user.email
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
        return db.query(models.User).filter(models.User.email == email).first()
    
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
        return db.query(models.User).filter(models.User.username == username).first()

class SceneService:
    @staticmethod
    def create_scene(db: Session, scene: schemas.SceneCreate, user_id: str) -> models.Scene:
        db_scene = models.Scene(
            title=scene.title,
            content=scene.content,
            summary=scene.summary,
            user_id=user_id
        )
        db.add(db_scene)
        db.commit()
        db.refresh(db_scene)
        return db_scene
    
    @staticmethod
    def get_scenes_by_user(db: Session, user_id: str, skip: int = 0, limit: int = 100) -> List[models.Scene]:
        return db.query(models.Scene).filter(
            models.Scene.user_id == user_id
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_scene_by_id(db: Session, scene_id: str, user_id: str) -> Optional[models.Scene]:
        return db.query(models.Scene).filter(
            models.Scene.id == scene_id,
            models.Scene.user_id == user_id
        ).first()
    
    @staticmethod
    def update_scene(db: Session, scene_id: str, user_id: str, scene_update: schemas.SceneUpdate) -> Optional[models.Scene]:
        db_scene = SceneService.get_scene_by_id(db, scene_id, user_id)
        if not db_scene:
            return None
        
        update_data = scene_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_scene, field, value)
        
        db.commit()
        db.refresh(db_scene)
        return db_scene
    
    @staticmethod
    def delete_scene(db: Session, scene_id: str, user_id: str) -> bool:
        db_scene = SceneService.get_scene_by_id(db, scene_id, user_id)
        if not db_scene:
            return False
        
        db.delete(db_scene)
        db.commit()
        return True
    
    @staticmethod
    def count_scenes_by_user(db: Session, user_id: str) -> int:
        return db.query(models.Scene).filter(models.Scene.user_id == user_id).count()