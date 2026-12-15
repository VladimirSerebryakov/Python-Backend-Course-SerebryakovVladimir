from pathlib import Path

import pytest
from flask.testing import FlaskClient

import server


@pytest.fixture
def client() -> FlaskClient:
    server.app.config.update(TESTING=True)
    return server.app.test_client()


def test_server_info(client: FlaskClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_data(as_text=True) == "My server"


def test_author(client: FlaskClient) -> None:
    response = client.get("/author")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data["name"], str)
    assert isinstance(data["course"], int)
    assert isinstance(data["age"], int)


@pytest.mark.parametrize(
    "query, expected",
    [
        ("a=1&b=2", 3),
        ("a=5&b=-4", 1),
        ("a=0&b=0", 0),
        ("a=-3&b=-7", -10),
        ("a=1", None),
        ("b=2", None),
        ("", None),
        ("a=abc&b=2", None),
        ("a=1&b=abc", None),
        ("a=1.5&b=2", None),
    ],
)
def test_sum(client: FlaskClient, query: str, expected: int | None) -> None:
    response = client.get(f"/sum?{query}")
    assert response.status_code == 200
    assert response.get_json() == {"sum": expected}


@pytest.mark.parametrize("content, expected", [("PORT=8000\n", 8000), ("", 5000), ("PORT=\n", 5000)])
def test_get_port(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, content: str, expected: int
) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text(content, encoding="utf-8")
    monkeypatch.setattr(server, "ENV_FILE", env_file)
    assert server.get_port() == expected


def test_get_port_without_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(server, "ENV_FILE", tmp_path / ".env")
    assert server.get_port() == 5000


@pytest.mark.parametrize("value", ["abc", "0", "65536"])
def test_get_port_invalid(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text(f"PORT={value}\n", encoding="utf-8")
    monkeypatch.setattr(server, "ENV_FILE", env_file)
    with pytest.raises(ValueError):
        server.get_port()
