# Definición de los endpoints REST para la gestión de tareas

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from aplicacion.base_de_datos import get_db
from aplicacion.esquemas import TaskCreate, TaskResponse, TaskUpdate
from aplicacion.modelos import Task, TaskStatus

# Router con prefijo /tasks; agrupa todos los endpoints de tareas
router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=List[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    """Devuelve la lista completa de tareas almacenadas.

    Args:
        db (Session): Sesión de base de datos inyectada por
            la dependencia ``get_db``.

    Returns:
        list[Task]: Lista con todas las tareas registradas en
            la base de datos.
    """
    return db.query(Task).all()


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Devuelve una tarea por su identificador.

    Args:
        task_id (int): Identificador único de la tarea.
        db (Session): Sesión de base de datos inyectada por
            la dependencia ``get_db``.

    Returns:
        Task: La tarea correspondiente al identificador.

    Raises:
        HTTPException: 404 si no existe una tarea con el
            identificador proporcionado.
    """
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarea no encontrada")
    return task


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    """Crea una nueva tarea y devuelve el recurso creado.

    Args:
        payload (TaskCreate): Esquema con los datos de la nueva
            tarea. Solo el título es obligatorio.
        db (Session): Sesión de base de datos inyectada por
            la dependencia ``get_db``.

    Returns:
        Task: La tarea recién creada con su identificador y
            fecha de creación asignados.
    """
    task = Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    """Actualiza parcialmente una tarea existente.

    Solo modifica los campos incluidos en el cuerpo de la
    petición. Las tareas en estado ``done`` no pueden
    actualizarse.

    Args:
        task_id (int): Identificador único de la tarea.
        payload (TaskUpdate): Esquema con los campos a
            actualizar. Todos son opcionales.
        db (Session): Sesión de base de datos inyectada por
            la dependencia ``get_db``.

    Returns:
        Task: La tarea con los campos actualizados.

    Raises:
        HTTPException: 404 si no existe una tarea con el
            identificador proporcionado.
        HTTPException: 400 si la tarea tiene estado ``done``.
    """
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    if task.status == TaskStatus.done:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot update a completed task",
        )
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Elimina una tarea de la base de datos.

    Args:
        task_id (int): Identificador único de la tarea.
        db (Session): Sesión de base de datos inyectada por
            la dependencia ``get_db``.

    Returns:
        None: Respuesta vacía con código de estado 204.

    Raises:
        HTTPException: 404 si no existe una tarea con el
            identificador proporcionado.
    """
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    db.delete(task)
    db.commit()
