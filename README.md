# API de Gestión de Tareas

API REST para gestionar tareas construida con FastAPI y SQLAlchemy.

## Endpoints disponibles

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/tasks/` | Lista todas las tareas |
| GET | `/tasks/{id}` | Obtiene una tarea por id |
| POST | `/tasks/` | Crea una nueva tarea |
| PATCH | `/tasks/{id}` | Actualiza parcialmente una tarea |
| DELETE | `/tasks/` | Elimina todas las tareas |
| DELETE | `/tasks/{id}` | Elimina una tarea por id |
