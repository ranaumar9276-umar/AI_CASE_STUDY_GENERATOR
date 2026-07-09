import requests
import os

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def analyze_github_repo(repo_url: str):
    # URL se owner/repo nikalna hai
    # https://github.com/facebook/react -> facebook/react
    parts = repo_url.strip().split("/")
    owner = parts[-2]
    repo = parts[-1]

    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    
    # 1. Repo details
    repo_api = f"https://api.github.com/repos/{owner}/{repo}"
    response = requests.get(repo_api, headers=headers)
    
    if response.status_code != 200:
        return {"error": "Repo not found or token issue"}
    
    data = response.json()
    
    # 2. Languages
    lang_api = f"https://api.github.com/repos/{owner}/{repo}/languages"
    lang_response = requests.get(lang_api, headers=headers)
    languages = list(lang_response.json().keys())
    
    result = {
        "project_title": data.get("name"),
        "description": data.get("description"),
        "stars": data.get("stargazers_count"),
        "languages_used": languages,
        "key_features": [data.get("topics", [])], # topics ko feature maan lete hain
        "tech_stack": languages
    }
    return result