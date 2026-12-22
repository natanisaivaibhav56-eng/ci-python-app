import pytest

from app.main import add, app, is_palindrome


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_add():
    assert add(2, 3) == 5


@pytest.mark.parametrize(
    "text, expected",
    [("racecar", True), ("Never odd or even", True), ("devops", False)],
)
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_add_endpoint(client):
    response = client.get("/add?a=1.5&b=2")
    assert response.status_code == 200
    assert response.get_json() == {"result": 3.5}


def test_add_endpoint_rejects_bad_input(client):
    response = client.get("/add?a=one&b=2")
    assert response.status_code == 400
