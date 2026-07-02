from mcp.server.fastmcp import FastMCP

# Initialize the FastMCP server
mcp = FastMCP("RavenEye")

@mcp.tool()
def run_pipeline() -> str:
    """
    Run the entire RavenEye pipeline (collecting RSS and GitHub entries and generating a report).

    Returns:
        The file path to the generated report brief.
    """
    from orchestrator import Orchestrator
    orchestrator = Orchestrator()
    return orchestrator.run()

@mcp.tool()
def scan_rss() -> list:
    """
    Scan the configured RSS feeds and collect relevant entries.

    Returns:
        A list of formatted RSS entry text snippets.
    """
    from agents.rss_agent import RSSAgent
    agent = RSSAgent()
    return agent.run()

@mcp.tool()
def scan_github() -> list:
    """
    Scan GitHub for trending projects matching configuration criteria.

    Returns:
        A list of formatted GitHub entry text snippets.
    """
    from agents.github_agent import GitHubAgent
    agent = GitHubAgent()
    return agent.run()

@mcp.tool()
def generate_report(entries: list) -> str:
    """
    Generate a markdown report brief from a list of entry text snippets.

    Args:
        entries: A list of formatted entry text snippets (from scan_rss or scan_github).

    Returns:
        The file path to the generated report brief.
    """
    from agents.report_agent import ReportAgent
    agent = ReportAgent()
    return agent.run(entries)

if __name__ == "__main__":
    mcp.run()
