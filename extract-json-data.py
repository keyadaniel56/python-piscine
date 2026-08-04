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


def main():
    data = fetch_user(1)
    if data is not None:
        print("User:", data["name"])
        print("Email:", data["email"])
        print("Company:", data["company"]["name"])


if __name__ == "__main__":
    main()