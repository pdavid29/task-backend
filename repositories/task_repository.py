from sqlalchemy.orm import Session
from model.task_model import Task

class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    # Obtener todas las tareas de un usuario específico
    def get_all_by_user(self, user_id: int):
        return self.db.query(Task).filter(Task.user_id == user_id).all()

    # Buscar una tarea específica de un usuario específico
    def get_by_id(self, task_id: int, user_id: int):
        return self.db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()

    # Guardar una nueva tarea en la BD
    def create(self, task: Task) -> Task:
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    # Guardar los cambios tras una actualización o eliminación
    def save_changes(self):
        self.db.commit()

    # Eliminar físicamente el registro de la BD
    def delete(self, task: Task):
        self.db.delete(task)
        self.db.commit()