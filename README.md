# API de Gestión de Tareas

API REST para gestionar el ciclo de vida de tareas construida con **FastAPI** y **SQLAlchemy**. Permite crear, consultar, actualizar parcialmente y eliminar tareas. Cada tarea posee un identificador único, título, descripción opcional, estado (`pending`, `in_progress`, `done`) y fecha de creación asignada automáticamente.

## Requisitos previos

| Requisito | Versión mínima |
|---|---|
| Python | 3.12+ |
| pip | incluido con Python |

### Dependencias principales

| Paquete | Versión | Propósito |
|---|---|---|
| FastAPI | 0.136.1 | Framework web asíncrono |
| SQLAlchemy | 2.0.49 | ORM y acceso a base de datos |
| Pydantic | 2.13.4 | Validación de datos |
| Uvicorn | 0.46.0 | Servidor ASGI |
| pytest | 9.0.3 | Framework de tests |
| httpx | 0.28.1 | Cliente HTTP para tests |
| anyio | 4.13.0 | Compatibilidad asíncrona |

## Instalación

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/jmojpar/gestor-tareas-api-grupo-1.git
   cd gestor-tareas-api-grupo-1
   ```

2. Crear y activar un entorno virtual:

   ```bash
   python -m venv venv

   # macOS / Linux
   source venv/bin/activate

   # Windows
   venv\Scripts\activate
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Cómo arrancar la aplicación

```bash
uvicorn aplicacion.principal:app --reload
```

La API quedará disponible en `http://127.0.0.1:8000`.

La documentación interactiva (Swagger UI) estará en `http://127.0.0.1:8000/docs`.

## Endpoints

### 1. Listar todas las tareas

| | |
|---|---|
| **Método** | `GET` |
| **Ruta** | `/tasks/` |
| **Parámetros** | Ninguno |

**Ejemplo curl:**

```bash
curl -X GET http://127.0.0.1:8000/tasks/
```

**Ejemplo de respuesta** (`200 OK`):

```json
[
  {
    "id": 1,
    "title": "Revisar documentación",
    "description": "Revisar la documentación del proyecto",
    "status": "pending",
    "created_at": "2025-05-27T10:00:00"
  }
]
```

---

### 2. Obtener una tarea por ID

| | |
|---|---|
| **Método** | `GET` |
| **Ruta** | `/tasks/{task_id}` |
| **Parámetros de ruta** | `task_id` (int) — Identificador de la tarea |

**Ejemplo curl:**

```bash
curl -X GET http://127.0.0.1:8000/tasks/1
```

**Ejemplo de respuesta** (`200 OK`):

```json
{
  "id": 1,
  "title": "Revisar documentación",
  "description": "Revisar la documentación del proyecto",
  "status": "pending",
  "created_at": "2025-05-27T10:00:00"
}
```

**Respuesta de error** (`404 Not Found`):

```json
{
  "detail": "Task not found"
}
```

---

### 3. Crear una nueva tarea

| | |
|---|---|
| **Método** | `POST` |
| **Ruta** | `/tasks/` |
| **Cuerpo (JSON)** | `title` (str, obligatorio), `description` (str, opcional), `status` (str, opcional — por defecto `"pending"`) |

Valores válidos para `status`: `"pending"`, `"in_progress"`, `"done"`.

**Ejemplo curl:**

```bash
curl -X POST http://127.0.0.1:8000/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Nueva tarea", "description": "Descripción de la tarea"}'
```

**Ejemplo de respuesta** (`201 Created`):

```json
{
  "id": 2,
  "title": "Nueva tarea",
  "description": "Descripción de la tarea",
  "status": "pending",
  "created_at": "2025-05-27T10:05:00"
}
```

---

### 4. Actualizar parcialmente una tarea

| | |
|---|---|
| **Método** | `PATCH` |
| **Ruta** | `/tasks/{task_id}` |
| **Parámetros de ruta** | `task_id` (int) — Identificador de la tarea |
| **Cuerpo (JSON)** | `title` (str, opcional), `description` (str, opcional), `status` (str, opcional) |

Solo se modifican los campos incluidos en el cuerpo de la petición. Las tareas con estado `done` no pueden ser actualizadas.

**Ejemplo curl:**

```bash
curl -X PATCH http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

**Ejemplo de respuesta** (`200 OK`):

```json
{
  "id": 1,
  "title": "Revisar documentación",
  "description": "Revisar la documentación del proyecto",
  "status": "in_progress",
  "created_at": "2025-05-27T10:00:00"
}
```

**Respuesta de error — tarea no encontrada** (`404 Not Found`):

```json
{
  "detail": "Task not found"
}
```

**Respuesta de error — tarea completada** (`400 Bad Request`):

```json
{
  "detail": "Cannot update a completed task"
}
```

---

### 5. Eliminar una tarea

| | |
|---|---|
| **Método** | `DELETE` |
| **Ruta** | `/tasks/{task_id}` |
| **Parámetros de ruta** | `task_id` (int) — Identificador de la tarea |

**Ejemplo curl:**

```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

**Respuesta exitosa:** `204 No Content` (sin cuerpo).

**Respuesta de error** (`404 Not Found`):

```json
{
  "detail": "Task not found"
}
```

## Cómo ejecutar los tests

```bash
pytest tests/ -v
```

Los tests utilizan una base de datos SQLite independiente (`test_tareas.db`) para garantizar el aislamiento respecto a la base de datos de producción (`tareas.db`). Las tablas se crean antes de cada test y se eliminan al finalizar.

## Estructura del proyecto

```
gestor-tareas-api-grupo-1/
├── aplicacion/                 # Paquete principal de la aplicación
│   ├── __init__.py             # Marca el directorio como paquete Python
│   ├── principal.py            # Punto de entrada: instancia FastAPI y registro de routers
│   ├── base_de_datos.py        # Configuración del engine, sesión y dependencia get_db
│   ├── modelos.py              # Modelos ORM (tabla tasks, enum TaskStatus)
│   ├── esquemas.py             # Esquemas Pydantic de entrada y respuesta
│   └── rutas/                  # Directorio de endpoints REST
│       ├── __init__.py         # Marca el directorio como paquete Python
│       └── tareas.py           # Endpoints CRUD de tareas
├── tests/                      # Suite de tests de integración
│   ├── __init__.py             # Marca el directorio como paquete Python
│   └── test_tasks.py           # Tests con pytest y SQLite aislada
├── requirements.txt            # Dependencias del proyecto
├── AGENTS.md                   # Documentación técnica y convenciones
├── .gitignore                  # Archivos excluidos del control de versiones
└── README.md                   # Este archivo
```
