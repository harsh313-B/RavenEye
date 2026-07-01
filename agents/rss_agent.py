from agents.base_agent import BaseAgent
from tools.rss_service import fetch_rss_entries


class RSSAgent(BaseAgent):
    """
    Agent responsible for collecting RSS entries.
    """

    name = "RSSAgent"

    def run(self):
        return fetch_rss_entries() or []