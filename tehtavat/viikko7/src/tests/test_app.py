import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as test_client:
        yield test_client


def test_game_selection_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Valitse pelimuoto" in response.get_data(as_text=True)


def test_player_game_records_round(client):
    client.post("/start", data={"mode": "a"})

    response = client.post(
        "/move",
        data={"first_move": "k", "second_move": "k"},
    )

    body = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Tasapelit" in body
    assert "<strong>1</strong>" in body
