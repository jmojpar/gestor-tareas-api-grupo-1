# API de Gestion de Tareas

API REST para gestionar tareas construida con FastAPI y SQLAlchemy.

## Endpoints disponibles

| Metodo | Ruta | Descripcion |
|---|---|---|
| GET | `/tasks/` | Lista todas las tareas |
| GET | `/tasks/{id}` | Obtiene una tarea por id |
| POST | `/tasks/` | Crea una nueva tarea |
| PATCH | `/tasks/{id}` | Actualiza parcialmente una tarea |
| PATCH | `/tasks/{id}/complete` | Marca una tarea como completada (done) |
| DELETE | `/tasks/{id}` | Elimina una tarea |
