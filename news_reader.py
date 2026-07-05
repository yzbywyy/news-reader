#!/usr/bin/env python3
"""news-reader — A quick CLI tool for reading the latest news headlines."""

import argparse
import json
import sys
import textwrap
from urllib.request import Request, urlopen
from urllib.error import URLError

SOURCES = {
    "hackernews": {
        "name": "Hacker News",
        "top_url": "https://hacker-news.firebaseio.com/v0/topstories.json",
        "item_url": "https://hacker-news.firebaseio.com/v0/item/{}.json",
    },
    "nytimes": {
        "name": "NYTimes",
        "rss": "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
    },
}


def fetch_json(url: str):
    req = Request(url, headers={"User-Agent": "news-reader/1.0"})
    with urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def fetch_hackernews(count: int = 10):
    try:
        top_ids = fetch_json(SOURCES["hackernews"]["top_url"])[:count]
    except URLError as e:
        print(f"[!] Failed to fetch Hacker News: {e}", file=sys.stderr)
        return []

    stories = []
    for sid in top_ids:
        try:
            item = fetch_json(SOURCES["hackernews"]["item_url"].format(sid))
            if isinstance(item, dict):
                stories.append({
                    "title": item.get("title", "(no title)"),
                    "url": item.get("url", f"https://news.ycombinator.com/item?id={sid}"),
                    "score": item.get("score", 0),
                    "by": item.get("by", "unknown"),
                    "comments": f"https://news.ycombinator.com/item?id={sid}",
                })
        except URLError:
            continue
        if len(stories) >= count:
            break
    return stories


def fetch_rss_feed(feed_url: str, count: int = 10):
    try:
        import xml.etree.ElementTree as ET
        req = Request(feed_url, headers={"User-Agent": "news-reader/1.0"})
        with urlopen(req, timeout=15) as resp:
            tree = ET.parse(resp)
        stories = []
        for item in tree.iter("item"):
            title = item.find("title")
            link = item.find("link")
            desc = item.find("description")
            stories.append({
                "title": title.text if title is not None else "(no title)",
                "url": link.text if link is not None else "",
                "description": desc.text[:200] if desc is not None and desc.text else "",
            })
            if len(stories) >= count:
                break
        return stories
    except Exception as e:
        print(f"[!] Failed to parse RSS feed: {e}", file=sys.stderr)
        return []


def display_stories(stories, source_name: str):
    if not stories:
        print(f"\n  (No stories available for {source_name})\n")
        return
    print(f"\n  📰  {source_name} — Top Stories\n  {'─' * 50}")
    for i, s in enumerate(stories, 1):
        title = s["title"]
        if len(title) > 90:
            title = title[:87] + "..."
        print(f"\n  {i:>2}. {title}")
        if s.get("score"):
            print(f"      ⬆ {s['score']} points  ·  by {s.get('by', 'unknown')}")
        if s.get("url"):
            wrapped = textwrap.fill(s["url"], width=70, initial_indent="      🔗 ", subsequent_indent="         ")
            print(wrapped)
    print(f"\n  {'─' * 50}\n")


def main():
    parser = argparse.ArgumentParser(
        description="📰 news-reader — Quickly read the latest news headlines from your terminal.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              news-reader                    # Show Hacker News top 10
              news-reader -n 5               # Show top 5
              news-reader --source nytimes   # Show NYTimes top stories
        """),
    )
    parser.add_argument("-n", "--count", type=int, default=10, help="Number of headlines (default: 10, max: 50)")
    parser.add_argument("-s", "--source", choices=["hackernews", "nytimes"], default="hackernews", help="News source")
    parser.add_argument("-j", "--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    args.count = max(1, min(args.count, 50))

    if args.source == "hackernews":
        stories = fetch_hackernews(args.count)
        source_name = "Hacker News"
    elif args.source == "nytimes":
        stories = fetch_rss_feed(SOURCES["nytimes"]["rss"], args.count)
        source_name = "NYTimes (RSS)"
    else:
        print(f"[!] Unknown source: {args.source}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(stories, indent=2, ensure_ascii=False))
    else:
        display_stories(stories, source_name)


if __name__ == "__main__":
    main()
