import requests


def fetch_post(post_id):
    """Fetch a single post from JSONPlaceholder API."""
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None


def main():
    post = fetch_post(1)
    if post is not None:
        print(post)


if __name__ == "__main__":
    main()