# tests/test_main.py
import json
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db

client = TestClient(app)

def setup_module():
    # create fresh DB
    init_db()

def test_signup_and_login_and_crud():
    # signup
    r = client.post("/auth/signup", json={"username":"wonder","email":"a@ex.com","password":"pass123"})
    assert r.status_code == 200

    # login (OAuth2 form)
    r = client.post("/auth/login", data={"username":"wonder","password":"pass123"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # create post (multipart)
    files = {
        "title": (None, "Hello"),
        "content": (None, "This is content"),
    }
    r = client.post("/posts", headers=headers, files=files)
    assert r.status_code == 201
    post_id = r.json()["id"]

    # get post
    r = client.get(f"/posts/{post_id}")
    assert r.status_code == 200

    # update post
    r = client.put(f"/posts/{post_id}", headers=headers, json={"title":"Updated"})
    assert r.status_code == 200
    assert r.json()["title"] == "Updated"

    # delete post
    r = client.delete(f"/posts/{post_id}", headers=headers)
    assert r.status_code == 204
