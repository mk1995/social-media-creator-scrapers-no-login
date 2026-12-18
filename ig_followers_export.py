#!/usr/bin/env python3
"""Export Instagram followers without login via devil_port369-owner/instagram-follower."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/instagram-follower"
FIELDS = ["username", "full_name", "url", "is_verified", "is_private", "profile_pic_url"]


def main() -> int:
    p = argparse.ArgumentParser(description="Export public Instagram followers to CSV (no login).")
    p.add_argument("--accounts", nargs="+", required=True, help="Instagram usernames or URLs")
    p.add_argument("--max-records", type=int, default=50)
    p.add_argument("--out", default="ig_followers.csv")
    args = p.parse_args()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN first.", file=sys.stderr)
        return 1
    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={"username": args.accounts, "max_records": args.max_records})
    rows = [{k: item.get(k, "") for k in FIELDS} for item in client.dataset(run["defaultDatasetId"]).iterate_items()]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} Instagram followers -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
