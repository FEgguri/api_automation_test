from core.validators import assert_user_structure


def test_list_users_returns_200(api_client):
    response = api_client.get("/users")

    assert response.status_code == 200
    body = response.json()

    assert isinstance(body, list)
    assert len(body) > 0
    assert_user_structure(body[0])
