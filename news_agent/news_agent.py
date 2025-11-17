"""news_agent.py

Daily AI news aggregation and content generation script.

TODO:
- Connect to one or more news APIs or RSS feeds.
- Filter for AI-related articles.
- Summarize using an LLM.
- Generate TikTok/short-form bullets or scripts.
- Save to disk or send to Notion/email.

This file is a skeleton to help you structure the project.
"""

import os
from dataclasses import dataclass
from typing import List, Dict, Any

from dotenv import load_dotenv
import requests

load_dotenv()  # Loads environment variables from .env at repo root


@dataclass
class Article:
    title: str
    url: str
    source: str
    summary: str | None = None


def fetch_raw_articles() -> List[Article]:
    """Fetch AI-related articles from one or more sources.

    Start simple: print a placeholder list, then integrate real APIs.
    """
    # TODO: integrate NewsAPI, RSS feeds, etc.
    return [
        Article(
            title="Example AI Breakthrough Article",
            url="https://example.com/ai-story",
            source="Example Source",
        )
    ]


def summarize_articles(articles: List[Article]) -> List[Article]:
    """Use an LLM to generate short summaries for each article."""
    # TODO: call OpenAI or another LLM provider to summarize
    for a in articles:
        a.summary = f"Short placeholder summary for: {a.title}"
    return articles


def generate_tiktok_script(articles: List[Article]) -> str:
    """Generate a short script or bullet list for TikTok content."""
    # TODO: refine prompt and structure
    lines = ["Here are today's big AI stories:"]
    for a in articles:
        lines.append(f"- {a.title} ({a.source})")
    return "\n".join(lines)


def main() -> None:
    articles = fetch_raw_articles()
    articles = summarize_articles(articles)
    script = generate_tiktok_script(articles)

    print("=== DAILY AI NEWS SUMMARY ===")
    for a in articles:
        print(f"\nTitle: {a.title}\nSource: {a.source}\nSummary: {a.summary}")

    print("\n=== TIKTOK SCRIPT DRAFT ===\n")
    print(script)


if __name__ == "__main__":
    main()
