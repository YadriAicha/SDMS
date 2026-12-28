def test_login_without_data(client):
    response = client.post("/auth/login", data={})

    assert response.status_code == 422


def test_access_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401


def test_access_with_invalid_token(client):
    headers = {
        "Authorization": "Bearer invalid_token"
    }

    response = client.get(
        "/auth/me",
        headers=headers
    )

    assert response.status_code == 401