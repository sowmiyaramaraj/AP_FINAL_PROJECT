from config.config import BASE_URL

def test_get_all_users(api_client):
    endpoint = f"{BASE_URL}/users"
    response = api_client.get(endpoint)

    # Print the response and status code
    print("Response:", response.json())
    print("Status Code:", response.status_code)

    # Verify that the response status code is 200 (OK)
    assert response.status_code == 200

    # Verify that the response contains a list of users
    assert isinstance(response.json(), list)

    assert len(response.json()) > 0  # Ensure that the list is not empty
    assert "id" in response.json()[0]  # Ensure that the first user has an 'id' field
    assert "name" in response.json()[0]  # Ensure that the first user has a 'name' field

    print("Test for GET all users passed successfully.")
