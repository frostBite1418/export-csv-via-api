import os
import requests
import csv
from requests.exceptions import (
    Timeout,
    ConnectionError,
    HTTPError,
    JSONDecodeError
)
from dotenv import load_dotenv

def main():
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    url = 'https://api.github.com/repos/octocat/Hello-World'
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json"
    }

    if not token: 
        print("Github token was not found.")
        return

    try:
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
    except Timeout:
        print("The request took too long...")
        return
    except ConnectionError:
        print("The API could not be reached.")
        return
    except HTTPError:
        status = r.status_code

        if status == 404:
            print("The repository was not found.")
        elif status == 403:
            print("Access is restricted or the API rate limit may have been reached.")
            print(r.headers.get("X-RateLimit-Remaining"))
            print(r.headers.get("X-RateLimit-Reset"))
        elif status == 401:
            print("Authentication failed. Check your credentials.")
            print(r.headers.get("X-RateLimit-Remaining"))
            print(r.headers.get("X-RateLimit-Reset"))
        elif 500 <= status <= 599:
            print("There is a server-side failure.")
        else:
            print(f"Unexpcted HTTP error: {status}")
        return

    try: 
        data = r.json()
    except JSONDecodeError:
        if r.status_code == 204:
            print("The request succeeded but returned no content.")
        else:
            print("The response is contained invalid json")
        return

    print(f"name: {data['name']}")
    print(f"language: {data['language']}")
    print(f"visibility: {data['visibility']}")

    with open('github.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['type', 'value'])

        for key, value in data.items():
            writer.writerow([key, value])



if __name__ == "__main__":
    main()