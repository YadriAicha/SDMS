def test_create_zone(client, admin_token):

    data = {
        "nom": "Zone Test",
        "code_postal": "30000"
    }

    headers = {
        "Authorization": f"Bearer {admin_token}"
    }

    response = client.post(
        "/zones/",
        json=data,
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["nom"] == "Zone Test"