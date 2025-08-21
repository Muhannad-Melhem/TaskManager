from pydantic import BaseModel, EmailStr
from typing import List, Optional

# --- User ---
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        orm_mode = True

# --- Task ---
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""

class TaskOut(BaseModel):
    id: int
    title: str
    description: str

    class Config:
        orm_mode = True

# --- User with Tasks ---
class UserWithTasks(UserOut):
    tasks: List[TaskOut] = []
