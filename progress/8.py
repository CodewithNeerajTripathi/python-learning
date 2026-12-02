import requests

response = requests.get("https://api.github.com/users/zzzxxx99999notreal")

print(response.status_code)

if response.status_code == 200:
    data = response.json()
    print(data["name"])
    print(data["public_repos"])
else:
    print("User not found")