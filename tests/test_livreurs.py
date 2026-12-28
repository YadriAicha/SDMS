def test_get_livreurs_without_token(client):
    response = client.get("/livreurs/")
    assert response.status_code == 401