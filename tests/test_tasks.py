import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from aplicacion.base_de_datos import Base, get_db
from aplicacion.principal import app

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_tareas.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client():
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def _create_task(client, **kwargs):
    payload = {"title": "Test task", **kwargs}
    resp = client.post("/tasks/", json=payload)
    assert resp.status_code == 201
    return resp.json()


def test_update_done_task_returns_400(client):
    task = _create_task(client, status="done")

    resp = client.patch(f"/tasks/{task['id']}", json={"title": "New title"})

    assert resp.status_code == 400
    assert resp.json()["detail"] == "Cannot update a completed task"


def test_update_pending_task_succeeds(client):
    task = _create_task(client)

    resp = client.patch(f"/tasks/{task['id']}", json={"title": "Updated"})

    assert resp.status_code == 200
    assert resp.json()["title"] == "Updated"


def test_update_in_progress_task_succeeds(client):
    task = _create_task(client, status="in_progress")

    resp = client.patch(
        f"/tasks/{task['id']}", json={"status": "done"}
    )

    assert resp.status_code == 200
    assert resp.json()["status"] == "done"


def test_update_done_task_status_change_blocked(client):
    task = _create_task(client, status="done")

    resp = client.patch(f"/tasks/{task['id']}", json={"status": "pending"})

    assert resp.status_code == 400
    assert resp.json()["detail"] == "Cannot update a completed task"


# ---------- Tests del campo categoria ----------


def test_create_task_with_categoria(client):
    task = _create_task(client, categoria="urgente")

    assert task["categoria"] == "urgente"


def test_create_task_without_categoria(client):
    task = _create_task(client)

    assert task["categoria"] is None


def test_update_categoria(client):
    task = _create_task(client)

    resp = client.patch(f"/tasks/{task['id']}", json={"categoria": "trabajo"})

    assert resp.status_code == 200
    assert resp.json()["categoria"] == "trabajo"


def test_list_tasks_shows_categoria(client):
    _create_task(client, categoria="personal")
    _create_task(client, categoria="trabajo")

    resp = client.get("/tasks/")

    assert resp.status_code == 200
    categorias = [t["categoria"] for t in resp.json()]
    assert categorias == ["personal", "trabajo"]


# ── Tests del campo prioridad ──────────────────────────────────────────


def test_create_task_default_priority(client):
    """La prioridad por defecto debe ser 'medium'."""
    task = _create_task(client)
    assert task["priority"] == "medium"


def test_create_task_explicit_priority(client):
    """Se puede crear una tarea con prioridad explícita."""
    for prio in ("low", "medium", "high"):
        task = _create_task(client, priority=prio)
        assert task["priority"] == prio


def test_create_task_invalid_priority(client):
    """Enviar una prioridad no válida devuelve 422."""
    resp = client.post("/tasks/", json={"title": "Bad prio", "priority": "urgent"})
    assert resp.status_code == 422


def test_update_task_priority(client):
    """Se puede actualizar la prioridad de una tarea pendiente."""
    task = _create_task(client)
    resp = client.patch(f"/tasks/{task['id']}", json={"priority": "high"})
    assert resp.status_code == 200
    assert resp.json()["priority"] == "high"


def test_update_task_invalid_priority(client):
    """Actualizar con prioridad no válida devuelve 422."""
    task = _create_task(client)
    resp = client.patch(f"/tasks/{task['id']}", json={"priority": "critical"})
    assert resp.status_code == 422


def test_list_tasks_filter_by_priority(client):
    """El filtro ?priority= devuelve solo las tareas con esa prioridad."""
    _create_task(client, priority="low")
    _create_task(client, priority="high")
    _create_task(client, priority="high")

    resp = client.get("/tasks/", params={"priority": "high"})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) == 2
    assert all(t["priority"] == "high" for t in data)


def test_list_tasks_filter_invalid_priority(client):
    """Filtrar con prioridad no válida devuelve 422."""
    resp = client.get("/tasks/", params={"priority": "urgent"})
    assert resp.status_code == 422
