from datetime import date, timedelta

import pytest


def test_due_date_lifecycle(client):
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    later = (date.today() + timedelta(days=2)).isoformat()
    empty = client.post("/todos", json={"title": "optional"})
    assert empty.json()["due_date"] is None
    created = client.post("/todos", json={"title": "dated", "due_date": tomorrow})
    assert created.status_code == 201
    assert created.json()["due_date"] == tomorrow
    path = f"/todos/{created.json()['id']}"
    updated = client.patch(path, json={"due_date": later})
    assert updated.status_code == 200
    assert updated.json()["due_date"] == later
    for body in ({"completed": True}, {"due_date": None}):
        assert client.patch(path, json=body).json()["due_date"] == later
    response = client.get("/todos")
    assert response.status_code == 200
    assert [row["due_date"] for row in response.json()] == [later, None]
    assert client.patch("/todos/999", json={"due_date": later}).status_code == 404


@pytest.mark.parametrize("value, status", [
    (date.today().isoformat(), 400),
    ((date.today() - timedelta(days=1)).isoformat(), 400),
    ("2099-02-29", 422),
    ("2099-1-01", 422),
    ("2099-01-01T00:00:00", 422),
    (4102444800, 422),
])
def test_invalid_due_date(client, value, status):
    body = {"title": "invalid", "due_date": value}
    assert client.post("/todos", json=body).status_code == status
    todo = client.post("/todos", json={"title": "original"}).json()
    assert client.patch(f"/todos/{todo['id']}", json=body).status_code == status
    assert client.get("/todos").json() == [todo]


def test_existing_todos_get_null_due_date(monkeypatch):
    from sqlalchemy import create_engine

    from app import database

    engine = create_engine("sqlite://")
    monkeypatch.setattr(database, "engine", engine)
    with engine.begin() as connection:
        connection.exec_driver_sql("CREATE TABLE todo (id INTEGER PRIMARY KEY, title TEXT)")
        connection.exec_driver_sql("INSERT INTO todo (title) VALUES ('existing')")
    database.init_db()
    database.init_db()
    with engine.connect() as connection:
        row = connection.exec_driver_sql("SELECT title, due_date FROM todo").one()
        assert tuple(row) == ("existing", None)
