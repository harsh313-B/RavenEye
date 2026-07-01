from tools.rss_service import fetch_rss_entries
from tools.github_service import fetch_github_trending
from tools.report_service import generate_report


def main():
    brief_entries = fetch_rss_entries() or []

    github_entries = fetch_github_trending() or []

    brief_entries.extend(github_entries)

    report_path = generate_report(brief_entries)

    print(f"\nBrief saved as: {report_path}")


if __name__ == "__main__":
    main()