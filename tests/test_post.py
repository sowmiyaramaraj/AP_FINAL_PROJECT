from config.config import BASE_URL

def test_post_new_user(api_client):
    endpoint = f"{BASE_URL}/posts"
    payload = {
        "title": "Automation Test User",
        "body": "This is a new user created for testing.",
        "userId": 1
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    response = api_client.post(endpoint, json=payload, headers=headers)

    # Print the response and status code
    print("Response:", response.json())
    print("Status Code:", response.status_code)

    # Verify that the response status code is 201 (Created)
    assert response.status_code == 201

    # Verify that the response contains the created user
    assert isinstance(response.json(), dict)
    assert "title" in response.json()
    assert "body" in response.json()
    assert "userId" in response.json()

    print("Test for POST new user passed successfully.")