import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


@pytest.mark.parametrize(
    "path, expected",
    [("/", "Welcome to the QA Demo Calculator"), ("/health", "ok")],
)
def test_status(path, expected):
    response = client.get(path)
    assert response.status_code == 200
    assert response.json() == {"result": expected}


@pytest.mark.parametrize(
    "path, a, b, expected",
    [
        ("/add", 2.5, 3, 5.5),
        ("/add", -5, 2, -3),
        ("/add", 0, 4, 4),
        ("/subtract", 8, 2.5, 5.5),
        ("/subtract", -5, -2, -3),
        ("/subtract", 0, 4, -4),
        ("/multiply", 2.5, 3, 7.5),
        ("/multiply", -5, 2, -10),
        ("/multiply", 4, 0, 0),
    ],
)
def test_calculation(path, a, b, expected):
    response = client.get(path, params={"a": a, "b": b})
    assert response.status_code == 200
    assert response.json() == {"result": expected}


@pytest.mark.parametrize("path", ["/add", "/subtract", "/multiply"])
@pytest.mark.parametrize(
    "params",
    [
        {"a": 1},
        {"b": 2},
        {"a": "abc", "b": 2},
        {"a": 1, "b": "NaN"},
        {"a": "inf", "b": 2},
    ],
)
def test_invalid_inputs(path, params):
    response = client.get(path, params=params)
    assert response.status_code == 422
    assert "detail" in response.json()


def test_overflow():
    response = client.get("/multiply", params={"a": "1e308", "b": 10})
    assert response.status_code == 422
