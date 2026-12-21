import urllib.request
import json

url = "https://api.github.com/users/octocat"

with urllib.request.urlopen(url) as response:

    print("Status Code:", response.status)

    user = json.loads(response.read())

    print("Login Name:", user["login"])
    print("Public Repositories:", user["public_repos"])
    print("Account Created:", user["created_at"])