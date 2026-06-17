from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from model.task_model import Task
from repositories.task_repository import TaskRepository
from schemas.task_schema import TaskCreate, TaskUpdate

class TaskService:
    def __init__(self, db: Session):
        self.task_repository = TaskRepository(db=db)

    def get_tasks(self, user_id: int):
        return self.task_repository.get_all_by_user(user_id)

    def get_task(self, task_id: int, user_id: int):
        task = self.task_repository.get_by_id(task_id, user_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tarea no encontrada o no tienes permisos para verla"
            )
        return task

    def create_task(self, task_data: TaskCreate, user_id: int):
        new_task = Task(
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority.lower(),  
            user_id=user_id
        )
        return self.task_repository.create(new_task)

    def update_task(self, task_id: int, task_data: TaskUpdate, user_id: int):
        task = self.get_task(task_id, user_id)
        
        if task_data.status is not None:
            nuevo_estado = task_data.status.lower()
            
            if task.status == "pending" and nuevo_estado == "done":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Regla de Negocio: Una tarea no puede pasar directamente de 'pendiente' a 'completada'. Debe pasar primero por 'en progreso'."
                )
            
            task.status = nuevo_estado

        if task_data.title is not None:
            task.title = task_data.title
        if task_data.description is not None:
            task.description = task_data.description
        if task_data.priority is not None:
            task.priority = task_data.priority.lower()

        self.task_repository.save_changes()
        return task
    
    def delete_task(self, task_id: int, user_id: int):
        task = self.task_repository.get_by_id(task_id, user_id)

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tarea no encontrada o no tienes permisos para eliminarla"
            )

        self.task_repository.delete(task)
        return {"detail": "Tarea eliminada exitosamente"}