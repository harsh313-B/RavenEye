import re 
import os
import requests
import feedparser
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

from tools.rss_service import fetch_rss_entries
from tools.github_service import fetch_github_trending

from config import (
    #RSS_FEEDS,
    RSS_ENTRY_LIMIT,
    OUTPUT_DIRECTORY,
    REPORT_PREFIX,
    REPORT_TITLE,
    GITHUB_API_URL,
    GITHUB_RESULTS_PER_QUERY,
    GITHUB_MIN_STARS,
    QUERY_CONFIGS,
    MINIMUM_RELEVANCE_SCORE,
    AI_BOOST_SCORE,
    AI_BOOST_KEYWORDS,
    CATEGORIES,
    RELEVANCE_KEYWORDS,
    NEGATIVE_KEYWORDS,
)
#RSS_FEEDS = [
#    "https://hnrss.org/frontpage",
#]
CATEGORIES = {
    "AI Research": [
        "ai",
        "llm",
        "machine learning",
        "deep learning",
        "neural network",
    ],

    "Internships": [
        "internship",
        "hiring",
        "career",
        "job",
        "opportunity",
    ],

    "Python": [
        "python",
        "pytorch",
        "django",
        "flask",
    ],

    "Open Source": [
        "open source",
        "github",
        "self-hosted",
    ],

    "Automation": [
        "agent",
        "automation",
        "workflow",
        "tool",
    ]
}

RELEVANCE_KEYWORDS = [
    "ai",
    "llm",
    "agent",
    "rag",
    "python",
    "pytorch",
    "automation",
    "machine learning",
    "deep learning",
    "data",
    "open source",
]

NEGATIVE_KEYWORDS = [
    "roblox",
    "discord booster",
    "token generator",
    "free download",
    "cookie extractor",
    "pumpfun",
    "crypto",
    "trading bot",
    "meme coin",
    "game bot",
    "auto fishing",
]

brief_entries = []



brief_entries = fetch_rss_entries()

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

os.makedirs("briefs", exist_ok=True)
filename = f"briefs/daily_brief_{timestamp}.md"

github_entries = fetch_github_trending()

brief_entries.extend(github_entries)
with open(filename, "w", encoding="utf-8") as file:

    file.write(f"# Daily AI Brief — {timestamp}\n\n")

    for entry in brief_entries:
        file.write(entry)

print(f"\nBrief saved as: {filename}")
