from config.config import BASE_URL

def test_delete_user(api_client):
    endpoint = f"{BASE_URL}/posts/1"
    response = api_client.delete(endpoint)

    # Print the response and status code
    print("Response:", response.text)
    print("Status Code:", response.status_code)

    # Verify that the response status code is 200 (OK)
    assert response.status_code == 200

    # Verify that the response body is empty
    assert response.text == "{}"

    print("Test for DELETE user passed successfully.")