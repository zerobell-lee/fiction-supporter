from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

# User schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Scene schemas
class SceneBase(BaseModel):
    title: str
    content: Optional[str] = ""
    summary: Optional[str] = ""

class SceneCreate(SceneBase):
    pass

class SceneUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    summary: Optional[str] = None

class SceneResponse(SceneBase):
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Scene list response
class SceneListResponse(BaseModel):
    scenes: List[SceneResponse]
    total: int