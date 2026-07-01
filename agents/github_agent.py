from agents.base_agent import BaseAgent
from tools.github_service import fetch_github_trending


class GitHubAgent(BaseAgent):
    """
    Agent responsible for GitHub discovery.
    """

    name = "GitHubAgent"

    def run(self):
        return fetch_github_trending() or []