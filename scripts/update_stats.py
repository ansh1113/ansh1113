import json, os, re, urllib.request

USER = "ansh1113"
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"}
if os.environ.get("GITHUB_TOKEN"):
    HEADERS["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS)) as r:
        return json.load(r)


user = get(f"https://api.github.com/users/{USER}")
repos, page = [], 1
while True:
    batch = get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}")
    repos += batch
    if len(batch) < 100:
        break
    page += 1

own = [r for r in repos if not r["fork"]]
stars = sum(r["stargazers_count"] for r in own)
forks = sum(r["forks_count"] for r in own)
line = f"**{stars}** stars · **{forks}** forks · **{user['followers']}** followers · **{len(own)}** original public repos"

text = open("README.md").read()
text = re.sub(
    r"<!--STATS:START-->.*?<!--STATS:END-->",
    f"<!--STATS:START-->\n{line}\n<!--STATS:END-->",
    text,
    flags=re.S,
)
open("README.md", "w").write(text)
