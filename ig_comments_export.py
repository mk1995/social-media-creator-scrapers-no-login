#!/usr/bin/env python3
"""Export Instagram post & Reel comments via devil_port369-owner/instagram-comments-scraper."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/instagram-comments-scraper"
FIELDS = ["comment_id", "username", "user_id", "is_verified", "text", "created_at_iso", "comment_like_count", "child_comment_count", "media_shortcode", "post_url"]


def main() -> int:
    p = argparse.ArgumentParser(description="Export Instagram post & Reel comments to CSV (no login).")
    p.add_argument("--posts", nargs="+", required=True, help="Instagram post/Reel URLs or shortcodes")
    p.add_argument("--max-comments", type=int, default=50)
    p.add_argument("--out", default="ig_comments.csv")
    args = p.parse_args()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN first.", file=sys.stderr)
        return 1
    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={"post_urls": args.posts, "max_comments": args.max_comments})
    rows = [{k: item.get(k, "") for k in FIELDS} for item in client.dataset(run["defaultDatasetId"]).iterate_items()]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} Instagram comments -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
