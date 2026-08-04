import json

import requests


def save_to_file(data, filename):
    """Save data to a JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print(f"Data saved to: {filename}")


def load_from_file(filename):
    """Load data from a JSON file."""
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    print("Data loaded from file")
    return data


def fetch_user(user_id):
    """Fetch a single user from JSONPlaceholder API."""
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None


def main():
    data = fetch_user(1)
    if data is not None:
        save_to_file(data, "api_data.json")
        loaded = load_from_file("api_data.json")
        if loaded is not None:
            print("User:", loaded["name"])
            print("Email:", loaded["email"])
            print("City:", loaded["address"]["city"])


if __name__ == "__main__":
    main()