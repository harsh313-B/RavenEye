import re
import feedparser
from bs4 import BeautifulSoup
import config

from tools.utils import (
    clean_html,
    normalize_text,
)

def fetch_rss_entries():
    brief_entries = []

    for url in config.RSS_FEEDS:
        print(f"\nReading feed: {url}\n")

        feed = feedparser.parse(url)

        for i, entry in enumerate(feed.entries[:10], start=1):

            title = entry.title.lower()

            summary = ""

            if hasattr(entry, "summary"):
                summary = entry.summary.lower()

            combined_text = title + " " + summary

            words = re.findall(r'\b\w+\b', combined_text)

            matched_category = None

            priority = "LOW"

            for category, keywords in config.CATEGORIES.items():

                for keyword in keywords:

                    keyword_words = keyword.lower().split()

                    if all(word in words for word in keyword_words):

                        matched_category = category

                        if category == "Internships":
                            priority = "HIGH"

                        elif category in ["AI Research", "Automation"]:
                            priority = "MEDIUM"

                        break

                if matched_category:
                    break

            if matched_category:

                clean_summary = ""

                if hasattr(entry, "summary"):

                    clean_html = BeautifulSoup(entry.summary, "html.parser")

                    clean_summary = clean_html.get_text()

                    clean_summary = clean_summary.strip()[:300]

                entry_text = f"""
                ## [{priority}] {matched_category}

                ### {entry.title}

                Link:
                {entry.link}

                Summary:
                {clean_summary}

                ---

                """

                brief_entries.append(entry_text)
        return brief_entries