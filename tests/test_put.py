from config.config import BASE_URL

def test_update_user(api_client):
    endpoint = f"{BASE_URL}/posts/1"
    payload = {
        "title": "Updated Automation Test User",
        "body": "This user has been updated for testing.",
        "userId": 1
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    response = api_client.put(endpoint, json=payload, headers=headers)

    # Print the response and status code
    print("Response:", response.json())
    print("Status Code:", response.status_code)

    # Verify that the response status code is 200 (OK)
    assert response.status_code == 200

    # Verify that the response contains the updated user
    assert isinstance(response.json(), dict)
    assert response.json()["title"] == "Updated Automation Test User"
    assert response.json()["body"] == "This user has been updated for testing."
    assert response.json()["userId"] == 1

    print("Test for PUT update user passed successfully.")