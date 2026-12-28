def test_get_destinataires_without_token(client):
    response = client.get("/destinataires/")
    assert response.status_code == 401