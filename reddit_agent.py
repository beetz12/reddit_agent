#!/usr/bin/env python3
"""reddit_agent — Lightweight Reddit research tool using PRAW.

Searches a subreddit (or all of Reddit) for posts matching a topic,
collects top comments, and prints a summary to stdout.

Usage:
    python reddit_agent.py --topic "AI Agents" --subreddit LocalLLaMA --limit 10
    python reddit_agent.py --topic "Python async" --limit 5
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import praw
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def build_client() -> praw.Reddit:
    """Initialize a read-only PRAW Reddit client from environment variables."""
    return praw.Reddit(
        client_id=os.environ["REDDIT_CLIENT_ID"],
        client_secret=os.environ["REDDIT_SECRET"],
        user_agent=os.environ.get("REDDIT_USER_AGENT", "reddit-agent/1.0"),
    )


def search_posts(
    reddit: praw.Reddit,
    topic: str,
    subreddit: str | None = None,
    limit: int = 10,
) -> list[dict]:
    """Search for posts matching *topic* and return structured results."""
    target = reddit.subreddit(subreddit) if subreddit else reddit.subreddit("all")
    posts = []

    for submission in target.search(topic, sort="relevance", limit=limit):
        # Collect top-level comments (up to 3)
        submission.comment_sort = "top"
        submission.comments.replace_more(limit=0)
        top_comments = []
        for comment in submission.comments[:3]:
            top_comments.append({
                "author": str(comment.author) if comment.author else "[deleted]",
                "score": comment.score,
                "body": comment.body[:300],
            })

        posts.append({
            "subreddit": str(submission.subreddit),
            "title": submission.title,
            "url": f"https://www.reddit.com{submission.permalink}",
            "score": submission.score,
            "num_comments": submission.num_comments,
            "top_comments": top_comments,
        })

    return posts


def print_results(posts: list[dict], topic: str) -> None:
    """Print a human-readable summary of search results."""
    print(f"\n{'=' * 60}")
    print(f"  Reddit Search: \"{topic}\"  —  {len(posts)} results")
    print(f"{'=' * 60}\n")

    for i, post in enumerate(posts, 1):
        print(f"{i}. [{post['subreddit']}] {post['title']}")
        print(f"   Score: {post['score']}  |  Comments: {post['num_comments']}")
        print(f"   {post['url']}")
        if post["top_comments"]:
            print(f"   Top comment ({post['top_comments'][0]['author']}, "
                  f"+{post['top_comments'][0]['score']}):")
            preview = post["top_comments"][0]["body"].replace("\n", " ")[:120]
            print(f"   > {preview}...")
        print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Reddit research agent")
    parser.add_argument("--topic", required=True, help="Search query")
    parser.add_argument("--subreddit", default=None, help="Subreddit to search (default: all)")
    parser.add_argument("--limit", type=int, default=10, help="Max posts to fetch (default: 10)")
    args = parser.parse_args()

    reddit = build_client()
    posts = search_posts(reddit, args.topic, args.subreddit, args.limit)
    print_results(posts, args.topic)


if __name__ == "__main__":
    main()
