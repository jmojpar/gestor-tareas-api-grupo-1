# API de Gestión de Tareas

API REST para gestionar tareas construida con FastAPI y SQLAlchemy. Permite crear, consultar, actualizar, completar y eliminar tareas.

## Stack tecnológico

| Capa | Tecnología |
|---|---|
| Framework web | FastAPI 0.136 |
| ORM | SQLAlchemy 2.0 |
| Validación | Pydantic 2 |
| Base de datos | SQLite (archivo `tareas.db`) |
| Servidor | Uvicorn |
| Tests | pytest + httpx (TestClient de FastAPI) |
| Python | 3.12+ |

## Cómo arrancar la API

1. Crear y activar el entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Arrancar el servidor de desarrollo:
   ```bash
   uvicorn aplicacion.principal:app --reload
   ```

La API quedará disponible en `http://127.0.0.1:8000`.
La documentación interactiva (Swagger UI) en `http://127.0.0.1:8000/docs`.

## Cómo ejecutar los tests

```bash
pytest tests/ -v
```

## Endpoints disponibles

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/tasks/` | Lista todas las tareas |
| GET | `/tasks/{id}` | Obtiene una tarea por id |
| POST | `/tasks/` | Crea una nueva tarea |
| PATCH | `/tasks/{id}` | Actualiza parcialmente una tarea |
| PATCH | `/tasks/{id}/complete` | Marca una tarea como completada (done) |
| DELETE | `/tasks/{id}` | Elimina una tarea |
