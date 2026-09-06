import sys
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

# Resolve the RavenEye project root regardless of where the server is launched.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Make project modules importable.
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Make RavenEye use its project root as the working directory.
os.chdir(PROJECT_ROOT)

# Initialize the FastMCP server
mcp = FastMCP("RavenEye")


@mcp.tool(
    annotations=ToolAnnotations(
        title="Run RavenEye Pipeline",
        readOnlyHint=False,
        destructiveHint=False,
        idempotentHint=False,
        openWorldHint=True,
    )
)
def run_pipeline() -> str:
    """
    Run the complete RavenEye intelligence pipeline.

    Collects AI intelligence from RSS feeds and GitHub,
    then generates a Markdown intelligence report.

    Returns:
        The file path to the generated report brief.
    """
    try:
        from orchestrator import Orchestrator

        orchestrator = Orchestrator()
        return orchestrator.run()

    except Exception as exc:
        return f"Pipeline execution failed: {exc}"


@mcp.tool(
    annotations=ToolAnnotations(
        title="Scan RSS Feeds",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=True,
    )
)
def scan_rss() -> list[str]:
    """
    Scan configured RSS feeds and collect relevant AI entries.

    Returns:
        A list of formatted RSS entry text snippets.
    """
    try:
        from agents.rss_agent import RSSAgent

        agent = RSSAgent()
        return agent.run()

    except Exception as exc:
        return [f"RSS scan failed: {exc}"]


@mcp.tool(
    annotations=ToolAnnotations(
        title="Scan GitHub",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=True,
    )
)
def scan_github() -> list[str]:
    """
    Scan GitHub for trending AI projects matching configuration criteria.

    Returns:
        A list of formatted GitHub entry text snippets.
    """
    try:
        from agents.github_agent import GitHubAgent

        agent = GitHubAgent()
        return agent.run()

    except Exception as exc:
        return [f"GitHub scan failed: {exc}"]


@mcp.tool(
    annotations=ToolAnnotations(
        title="Generate Intelligence Report",
        readOnlyHint=False,
        destructiveHint=False,
        idempotentHint=False,
        openWorldHint=False,
    )
)
def generate_report(entries: list[str]) -> str:
    """
    Generate a Markdown intelligence report from collected entries.

    Args:
        entries: A list of formatted RSS or GitHub entry text snippets.

    Returns:
        The file path to the generated report brief.
    """
    try:
        from agents.report_agent import ReportAgent

        agent = ReportAgent()
        return agent.run(entries)

    except Exception as exc:
        return f"Report generation failed: {exc}"


if __name__ == "__main__":
    mcp.run()