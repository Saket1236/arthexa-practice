import urllib.request
import urllib.error
import json


# Function to fetch data from an API

def fetch_data(url):

    try:
        with urllib.request.urlopen(url, timeout=10) as response:

            print("Status Code:", response.status)

            data = json.loads(response.read())

            return data

    except urllib.error.HTTPError as error:
        print("HTTP Error:", error.code)
        print("Reason:", error.reason)

    except urllib.error.URLError as error:
        print("Connection Error:", error.reason)

    except TimeoutError:
        print("Request timed out.")

    except json.JSONDecodeError:
        print("Invalid JSON response.")

    return None


# Main function

def main():

    # GitHub API

    print("GitHub API")

    url = "https://api.github.com/users/octocat"

    user = fetch_data(url)

    if user is not None:

        print("Login Name:", user["login"])
        print("Public Repositories:", user["public_repos"])
        print("Account Created:", user["created_at"])


    # Invalid GitHub User

    print("\nInvalid GitHub User")

    url = "https://api.github.com/users/this-user-should-not-exist-12345"

    fetch_data(url)


    # Random Dog API

    print("\nRandom Dog API")

    url = "https://dog.ceo/api/breeds/image/random"

    dog = fetch_data(url)

    if dog is not None:

        print("Dog Image URL:", dog["message"])


# Execute the program

if __name__ == "__main__":
    main()