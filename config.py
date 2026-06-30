"""
RavenEye Configuration
======================
Centralized configuration for RavenEye.

Changing values here should not require modifying application logic.
"""

# ==========================================================
# RSS Configuration
# ==========================================================

RSS_FEEDS = [
    "https://hnrss.org/frontpage",
]

RSS_ENTRY_LIMIT = 10


# ==========================================================
# Output Configuration
# ==========================================================

OUTPUT_DIRECTORY = "briefs"

REPORT_PREFIX = "daily_brief"

REPORT_TITLE = "Daily AI Brief"


# ==========================================================
# GitHub Configuration
# ==========================================================

GITHUB_API_URL = "https://api.github.com/search/repositories"

GITHUB_RESULTS_PER_QUERY = 5

GITHUB_MIN_STARS = 50

EMERGING_WINDOW_DAYS = 7

RECENT_WINDOW_DAYS = 30


QUERY_CONFIGS = [
    {
        "label": "🔥 PRIORITY 1 — Emerging",
        "priority": "CRITICAL",
        "days": EMERGING_WINDOW_DAYS,
    },
    {
        "label": "⚡ PRIORITY 2 — Recent",
        "priority": "HIGH",
        "days": RECENT_WINDOW_DAYS,
    },
]


# ==========================================================
# Scoring Configuration
# ==========================================================

MINIMUM_RELEVANCE_SCORE = 3

AI_BOOST_SCORE = 2


AI_BOOST_KEYWORDS = [
    "llm",
    "agent",
    "rag",
    "pytorch",
    "machine learning",
    "deep learning",
]


# ==========================================================
# RSS Categories
# ==========================================================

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


# ==========================================================
# Relevance Keywords
# ==========================================================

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