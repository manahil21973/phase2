import requests
import json

def test_register():
    url = "http://localhost:8000/api/v1/auth/register"

    data = {
        "email": "test@example.com",
        "password": "shortpass123",
        "name": "Test User"
    }

    try:
        response = requests.post(url, json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")

        if response.status_code >= 400:
            print("Headers:", response.headers)
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    test_register()