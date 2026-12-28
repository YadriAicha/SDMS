def test_chatbot_without_data(client):
    response = client.post(
        "/chatbot/messages",
        json={}
    )

    assert response.status_code == 422