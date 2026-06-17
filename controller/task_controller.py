from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from config.database import get_db
from model.user_model import User
from schemas.task_schema import TaskCreate, TaskUpdate, TaskResponse
from services.task_service import TaskService
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = TaskService(db=db)
    return service.create_task(task_data=task_data, user_id=current_user.id)

@router.get("", response_model=List[TaskResponse], status_code=status.HTTP_200_OK)
def get_tasks(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = TaskService(db=db)
    return service.get_tasks(user_id=current_user.id)

@router.get("/{id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def get_task(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = TaskService(db=db)
    return service.get_task(task_id=id, user_id=current_user.id)

@router.put("/{id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def update_task(id: int, task_data: TaskUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = TaskService(db=db)
    return service.update_task(task_id=id, task_data=task_data, user_id=current_user.id)

@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_task(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = TaskService(db=db)
    return service.delete_task(task_id=id, user_id=current_user.id)