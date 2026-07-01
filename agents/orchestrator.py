from agents.rss_agent import RSSAgent
from agents.github_agent import GitHubAgent
from agents.report_agent import ReportAgent


class Orchestrator:
    """
    Coordinates the execution of all RavenEye agents.
    """

    def __init__(self):
        self.rss_agent = RSSAgent()
        self.github_agent = GitHubAgent()
        self.report_agent = ReportAgent()

    def run(self):
        """
        Execute the RavenEye pipeline.
        """

        entries = self.rss_agent.run()

        github_entries = self.github_agent.run()

        entries.extend(github_entries)

        report_path = self.report_agent.run(entries)

        return report_path