import os
from datetime import datetime

from config import (
    OUTPUT_DIRECTORY,
    REPORT_PREFIX,
    REPORT_TITLE,
)

def generate_report(brief_entries):
    """
    Generate the daily RavenEye markdown report.

    Args:
        brief_entries (list): List of markdown entries.

    Returns:
        str: Path to the generated report.
    """

    # Existing report generation code goes here
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    os.makedirs("briefs", exist_ok=True)
    
    filename = f"briefs/daily_brief_{timestamp}.md"

    with open(filename, "w", encoding="utf-8") as file:

        file.write(f"# Daily AI Brief — {timestamp}\n\n")

        for entry in brief_entries:
            file.write(entry)

    #print(f"\nBrief saved as: {filename}")

    return filename