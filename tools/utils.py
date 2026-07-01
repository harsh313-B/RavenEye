import re
from bs4 import BeautifulSoup

from config import (
    AI_BOOST_KEYWORDS,
    RELEVANCE_KEYWORDS,
    NEGATIVE_KEYWORDS,
)

def clean_html(text: str) -> str:
    """
    Remove HTML tags from text.
    """
    if not text:
        return ""

    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(" ", strip=True)

def normalize_text(text: str) -> str:
    """
    Normalize text for keyword matching.
    """
    if not text:
        return ""

    text = clean_html(text)
    return text.lower()

def calculate_relevance_score(text: str) -> int:
    score = 0

    normalized = normalize_text(text)

    words = set(re.findall(r"\b\w+\b", normalized))

    for keyword in RELEVANCE_KEYWORDS:
        if keyword in words:
            score += 1

    for keyword in AI_BOOST_KEYWORDS:
        if keyword in words:
            score += 2

    return score

def contains_negative_keywords(text: str) -> bool:
    normalized = normalize_text(text)

    for keyword in NEGATIVE_KEYWORDS:
        if keyword in normalized:
            return True

    return False

def calculate_opportunity_rank(score: int) -> str:
    if score >= 5:
        return "S"
    elif score >= 4:
        return "A"
    elif score == 3:
        return "B"
    elif score == 2:
        return "C"
    else:
        return "D"