def test_get_clients_without_token(client):
    response = client.get("/clients/")

    assert response.status_code == 401