import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_get_notes():
    client = app.test_client()
    response = client.get("/notes")
    assert response.status_code == 200


def test_add_note():
    client = app.test_client()
    response = client.post("/notes", json={"text": "Test note"})
    assert response.status_code == 201
    assert response.json["text"] == "Test note"


def test_add_empty_note():
    client = app.test_client()
    response = client.post("/notes", json={"text": ""})
    assert response.status_code == 400


def test_delete_note():
    client = app.test_client()

    add_response = client.post("/notes", json={"text": "Delete me"})
    note_id = add_response.json["id"]

    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200


def test_delete_missing_note():
    client = app.test_client()
    response = client.delete("/notes/999")
    assert response.status_code == 404
