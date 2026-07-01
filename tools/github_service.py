import requests
from datetime import datetime, timedelta

from tools.utils import (
    calculate_relevance_score,
    calculate_opportunity_rank,
    contains_negative_keywords,
)

from config import (
    GITHUB_API_URL,
    GITHUB_RESULTS_PER_QUERY,
    GITHUB_MIN_STARS,
    QUERY_CONFIGS,
    MINIMUM_RELEVANCE_SCORE,
    AI_BOOST_SCORE,
    AI_BOOST_KEYWORDS,
    RELEVANCE_KEYWORDS,
    NEGATIVE_KEYWORDS,
)

def fetch_github_trending():

    url = "https://api.github.com/search/repositories"
    seven_day_date = (
        datetime.now() - timedelta(days=7)
    ).strftime("%Y-%m-%d")

    thirty_day_date = (
        datetime.now() - timedelta(days=30)
    ).strftime("%Y-%m-%d")

    query_configs = [

        {
            "label": "🔥 PRIORITY 1 — Emerging",
            "date": seven_day_date,
            "priority": "CRITICAL"
        },

        {
            "label": "⚡ PRIORITY 2 — Recent",
            "date": thirty_day_date,
            "priority": "HIGH"
        }
    ]

    github_entries = []
    seen_repos = set()

    for config in query_configs:

        params = {
            "q": (
                f"AI OR machine-learning OR automation "
                f"created:>{config['date']}"
            ),
            "sort": "stars",
            "order": "desc",
            "per_page": 5
        }

        response = requests.get(url, params=params)
        print("Status:", response.status_code)

        data = response.json()
        print(
            f"{config['label']} ->",
            len(data.get("items", [])),
            "repos"
        )
        print("GitHub API returned:", len(data.get("items", [])), "repos")

        for repo in data.get("items", []):
            
            if repo["full_name"] in seen_repos:
                continue

            seen_repos.add(repo["full_name"])

            if repo["stargazers_count"] < 50:
                continue

            repo_text = (
                repo["full_name"] + " " +
                (repo.get("description") or "")
            ).lower()

            skip_repo = False

            for bad_word in NEGATIVE_KEYWORDS:
                if bad_word in repo_text:
                    skip_repo = True
                    break

            if skip_repo:
                print(f"Rejected: {repo['full_name']}")
                continue

            score = 0

            for keyword in RELEVANCE_KEYWORDS:
                if keyword in repo_text:
                    score += 1

            AI_BOOST = [
                "llm",
                "agent",
                "rag",
                "pytorch",
                "machine learning",
                "deep learning",
            ]

            for keyword in AI_BOOST:
                if keyword in repo_text:
                    score += 2

            if score < 3:
                continue

            if score >= 5:
                opportunity_rank = "S"

            elif score >= 4:
                opportunity_rank = "A"

            elif score >= 3:
                opportunity_rank = "B"

            else:
                opportunity_rank = "C"

            created_at = repo["created_at"]
            updated_at = repo["updated_at"]

            entry = f"""
        ## [{config['priority']}] GitHub Project

        ### {repo['full_name']}

        Category:
        {config['label']}

        Stars:
        {repo['stargazers_count']}

        Opportunity Rank:
        {opportunity_rank}

        Relevance Score:
        {score}
        
        Created:
        {created_at}

        Last Updated:
        {updated_at}

        Link:
        {repo['html_url']}

        Description:
        {repo.get('description', 'No description')}

        ---

        """
            print("Repo:", repo["full_name"])
            print("Adding repo:", repo["full_name"])
            github_entries.append(entry)

    return github_entries