import requests

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/9999",
]


def fetch_data(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        print("Success: Data fetched successfully")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
    except requests.exceptions.Timeout:
        print("Timeout Error: The request timed out")
    except requests.exceptions.ConnectionError:
        print("Connection Error: Failed to connect to the server")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


for url in urls:
    fetch_data(url)