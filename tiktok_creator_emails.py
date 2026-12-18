#!/usr/bin/env python3
"""Extract TikTok creator bios, emails & phones via devil_port369-owner/tiktok-profile-scraper."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/tiktok-profile-scraper"
FIELDS = ["ProfileLink", "authorUserName", "authorNickName", "ExtractedEmails", "ExtractedPhones", "Bio"]


def main() -> int:
    p = argparse.ArgumentParser(description="Scrape TikTok profile bios, emails & phones without login.")
    p.add_argument("--urls", nargs="+", required=True, help="TikTok profile URLs")
    p.add_argument("--out", default="tiktok_creators.csv")
    args = p.parse_args()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN first.", file=sys.stderr)
        return 1
    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={"directUrls": args.urls})
    rows = [{k: item.get(k, "") for k in FIELDS} for item in client.dataset(run["defaultDatasetId"]).iterate_items()]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} TikTok profiles -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
