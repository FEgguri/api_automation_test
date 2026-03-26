def test_get_unknown_user_returns_404(api_client):
    response = api_client.get("/users/9999")

    assert response.status_code == 404
    assert response.json() == {}


def test_get_unknown_endpoint_returns_404(api_client):
    response = api_client.get("/not-found")

    assert response.status_code == 404

