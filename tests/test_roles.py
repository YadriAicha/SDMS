def test_users_access_without_authentication(client):
    response = client.post("/auth/users", json={})

    assert response.status_code == 401