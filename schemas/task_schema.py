from datetime import datetime
from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    priority: str = Field(default="medium", description="low, medium or high")

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = Field(None, description="pending, in_progress or done")
    priority: str | None = Field(None, description="low, medium or high")

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    priority: str
    user_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}