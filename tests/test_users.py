from core.validators import assert_user_structure


def test_get_single_user_returns_expected_data(api_client):
    response = api_client.get("/users/1")

    assert response.status_code == 200
    body = response.json()

    assert_user_structure(body)
    assert body["id"] == 1
    assert body["email"] == "Sincere@april.biz"
    assert "@" in body["email"]


def test_create_user_returns_created_user(api_client):
    payload = {
        "title": "qa-portfolio",
        "body": "api automation practice",
        "userId": 1,
    }

    response = api_client.post("/posts", json=payload)

    assert response.status_code == 201
    body = response.json()

    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert isinstance(body["id"], int)
