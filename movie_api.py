import requests

def get_posts():
    print("Loading...")

    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts",
            timeout=10
        )
        response.raise_for_status()

        posts = response.json()

        print("\nPost titles:")
        for post in posts[:5]:
            print("-", post["title"])

    except requests.exceptions.Timeout:
        print("Error: Request timed out")
    except requests.exceptions.ConnectionError:
        print("Error: Connection failed")
    except requests.exceptions.HTTPError as e:
        print("HTTP Error:", e)
    except Exception as e:
        print("Unexpected error:", e)

get_posts()