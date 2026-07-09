import os
import requests
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_github_repo(repo_url: str):
    try:
        parts = repo_url.split("github.com/")[1].split("/")
        owner, repo = parts[0], parts[1]

        api_url = f"https://api.github.com/repos/{owner}/{repo}"
        headers = {"Authorization": f"token {GITHUB_TOKEN}"} if GITHUB_TOKEN else {}

        response = requests.get(api_url, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()

        # README bhi nikal rahe hain ab
        readme_url = f"https://api.github.com/repos/{owner}/{repo}/readme"
        readme_res = requests.get(readme_url, headers=headers, timeout=10)
        readme_content = ""
        if readme_res.status_code == 200:
            import base64
            readme_content = base64.b64decode(readme_res.json().get('content', '')).decode('utf-8')[:2000] # 2000 chars

        return {
            "name": data.get("name"),
            "full_name": data.get("full_name"),
            "description": data.get("description"),
            "language": data.get("language"),
            "stars": data.get("stargazers_count"),
            "forks": data.get("forks_count"),
            "open_issues": data.get("open_issues_count"),
            "created_at": data.get("created_at"),
            "url": data.get("html_url"),
            "topics": data.get("topics", []),
            "readme": readme_content
        }
    except Exception as e:
        return {"error": f"GitHub Error: {str(e)}"}

def generate_case_study(github_data: dict, user_description: str): # YAHAN PARAMETER ADD KIYA
    try:
        if "error" in github_data:
            return f"<h1>Error</h1><p>{github_data['error']}</p>"

        # PREMIUM PROMPT - MCKINSEY / YC STYLE
        prompt = f"""
You are a Senior Tech Consultant at McKinsey Digital. Write a premium, investor-grade Case Study for CTOs and VCs.

Client Goal: {user_description} # YE NAYA ADD HUA

Project Data:
Name: {github_data['name']}
Description: {github_data['description']}
Stars: {github_data['stars']}
Forks: {github_data['forks']}
Language: {github_data['language']}
Topics: {', '.join(github_data['topics']) if github_data['topics'] else 'N/A'}
README Snippet: {github_data['readme']}

TONE: Professional, Analytical, Confident, USA Startup Style. Use strong metrics and business impact.

Format EXACTLY like this in Markdown:

# Case Study: {github_data['name']}
*A Deep Dive into Architecture, Market Impact, and Technical Innovation*

## Executive Summary
Provide a 3-4 sentence overview. What is {github_data['name']}, what problem does it solve, and what is its key achievement. Mention {github_data['stars']} GitHub stars as social proof.

## The Problem Statement
Explain the industry-wide problem in 4-5 lines. What was broken before this project existed? Use business language. Connect it to Client Goal: {user_description}

## The Solution & Architecture
Detail how {github_data['name']} solves this in 4-5 lines. Explain the core philosophy and technical approach.

## Technology Stack & Innovation
- **Primary Language**: {github_data['language']}
- **Ecosystem**: {', '.join(github_data['topics']) if github_data['topics'] else 'N/A'}
- **Key Innovation**: Explain what makes the architecture or approach of this project unique.

## Key Features & Business Value
- **Feature 1**: Explain feature and its business impact
- **Feature 2**: Explain feature and its business impact
- **Feature 3**: Explain feature and its business impact

## Market Impact & Adoption
Analyze the traction. With {github_data['stars']} stars and {github_data['forks']} forks, discuss its adoption. Who is likely using it and why is it important for the industry.

## Implementation Highlights
Mention 2-3 key technical decisions based on README.

## Challenges & Solutions
What challenges would a team face while building this and how to solve them.

## Conclusion & Future Outlook
Provide a 3-4 sentence conclusion. Why will this project continue to grow and dominate its space?
"""

        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile", # Bara model for premium quality
            temperature=0.6,
            max_tokens=2500
        )
        return chat_completion.choices[0].message.content

    except Exception as e:
        return f"<h1>Error</h1><p>Groq Error: {str(e)}</p>"