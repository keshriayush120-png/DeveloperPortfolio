cat << 'EOF' > API/github_info.py
import json
import urllib.request

cat << 'EOF' > API/github_info.py
import json
import urllib.request

USERNAME = "keshriayush120-png"
USER_URL = f"https://api.github.com/users/{USERNAME}"
REPOS_URL = f"https://api.github.com/users/{USERNAME}/repos?sort=updated&per_page=5"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "DeveloperPortfolio-App"})
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    user = fetch_json(USER_URL)
    print(f"Name      : {user.get('name') or USERNAME}")
    print(f"Username  : {user.get('login')}")
    print(f"Profile   : {user.get('html_url')}")
    print(f"Repos     : {user.get('public_repos')}")
    print(f"Followers : {user.get('followers')}")
    print("\nRecent Public Repositories:")

    repos = fetch_json(REPOS_URL)
    if not repos:
        print("- No public repositories found yet.")
        return

    for repo in repos:
        lang = repo.get("language") or "N/A"
        print(f"- {repo['name']} ({lang}) -> {repo['html_url']}")


if __name__ == "__main__":
    main()
EOF
