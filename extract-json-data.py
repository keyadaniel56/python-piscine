import json

import requests


def fetch_user(user_id):
    """Fetch a single user from JSONPlaceholder API."""
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: Received status code {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None


def extract_user_info(data):
    """Extract key user information from the API response."""
    return {
        "name": data["name"],
        "email": data["email"],
        "company": data["company"]["name"],
    }


def main():
    data = fetch_user(1)
    if data is not None:
        user_info = extract_user_info(data)
        print("User:", user_info["name"])
        print("Email:", user_info["email"])
        print("Company:", user_info["company"])


if __name__ == "__main__":
    main()