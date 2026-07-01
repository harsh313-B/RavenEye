from agents.base_agent import BaseAgent
from tools.report_service import generate_report


class ReportAgent(BaseAgent):
    """
    Agent responsible for generating the final report.
    """

    name = "ReportAgent"

    def run(self, entries):
        return generate_report(entries)