import json

import requests


def fetch_post(post_id):
    """Fetch a single post from JSONPlaceholder API."""
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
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
    post = fetch_post(1)
    if post is not None:
        print(json.dumps(post, indent=2))


if __name__ == "__main__":
    main()