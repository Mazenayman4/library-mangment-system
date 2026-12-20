import os
import subprocess
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from library import Library


def make_client(monkeypatch, secret="test-secret"):
    monkeypatch.setenv("DEPLOY_SECRET", secret)
    monkeypatch.delenv("WSGI_FILE", raising=False)
    app = create_app(Library(":memory:"))
    return app.test_client()


def test_deploy_without_secret_is_refused(monkeypatch):
    client = make_client(monkeypatch)
    assert client.post("/deploy").status_code == 403


def test_deploy_with_wrong_secret_is_refused(monkeypatch):
    client = make_client(monkeypatch)
    response = client.post("/deploy", headers={"X-Deploy-Secret": "wrong"})
    assert response.status_code == 403


def test_deploy_is_refused_when_server_has_no_secret(monkeypatch):
    client = make_client(monkeypatch, secret="")
    response = client.post("/deploy", headers={"X-Deploy-Secret": ""})
    assert response.status_code == 403


def test_deploy_with_right_secret_pulls_code(monkeypatch):
    calls = []

    def fake_run(command, **kwargs):
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, stdout="Already up to date.", stderr="")

    monkeypatch.setattr(subprocess, "run", fake_run)
    client = make_client(monkeypatch)
    response = client.post("/deploy", headers={"X-Deploy-Secret": "test-secret"})
    assert response.status_code == 200
    assert calls == [["git", "pull", "--ff-only"]]


def test_deploy_only_accepts_post(monkeypatch):
    client = make_client(monkeypatch)
    assert client.get("/deploy").status_code == 405