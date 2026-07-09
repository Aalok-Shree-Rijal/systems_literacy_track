import requests

username = "username"  # Your GitHub username
url = f"https://api.github.com/users/{username}/repos"

# paste your token here (look at readme.txt for more info)
token = "yourgithubtoken"

# taking authorization
headers = {
    "Authorization": f"token {token}",
    "User-Agent": "python-requests"
}

response = requests.get(url, headers=headers)
print("Status Code:", response.status_code)

repos = response.json()
if response.status_code == 200:
    print(f"Repositories for {username}:")
    for repo in repos:
        print("-", repo["name"])
else:
    print("Error:", repos)
