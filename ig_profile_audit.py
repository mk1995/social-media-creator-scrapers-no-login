#!/usr/bin/env python3
"""Audit Instagram profiles in bulk via devil_port369-owner/instagram-complete-profile-scraper-ppr."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/instagram-complete-profile-scraper-ppr"
FIELDS = ["insta_id", "username", "full_name", "followers", "followings", "total_posts", "is_verified", "is_private", "biography", "URL"]


def main() -> int:
    p = argparse.ArgumentParser(description="Bulk audit Instagram bios, followers & post counts (no cookies).")
    p.add_argument("--accounts", nargs="+", required=True, help="Instagram usernames or URLs")
    p.add_argument("--out", default="ig_profiles.csv")
    args = p.parse_args()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN first.", file=sys.stderr)
        return 1
    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={"directUrls": args.accounts})
    rows = [{k: item.get(k, "") for k in FIELDS} for item in client.dataset(run["defaultDatasetId"]).iterate_items()]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} Instagram profiles -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
