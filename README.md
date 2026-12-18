# Cookieless TikTok & Instagram Creator Scrapers (No Login — Python CLI Suite)

Four lightweight Python CLI recipes to extract **TikTok creator emails & bios**, **Instagram followers**, **full Instagram profile metrics**, and **Instagram post/Reel comments** with **zero logins and zero session cookies**.

Powered by 5.0★-rated DataFusionX Apify Actors:
1. **[TikTok Profile & Email Scraper](https://apify.com/devil_port369-owner/tiktok-profile-scraper)** (`5.0★` · `750+ users` · `From $2.00/1K`)
2. **[Instagram Followers Scraper](https://apify.com/devil_port369-owner/instagram-follower)** (`4.99★` · `720+ users` · `From $2.80/1K`)
3. **[Instagram Complete Profile Scraper](https://apify.com/devil_port369-owner/instagram-complete-profile-scraper-ppr)** (`4.97★` · `22K+ runs` · `From $2.25/1K`)
4. **[Instagram Comments Scraper](https://apify.com/devil_port369-owner/instagram-comments-scraper)** (`4.99★` · `From $1.25/1K`)

---

## Quickstart

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"
```

### 1. TikTok Creator Emails & Bios
```bash
python tiktok_creator_emails.py --urls https://www.tiktok.com/@tiktok --out tiktok_creators.csv
```

### 2. Export Competitor Instagram Followers (No Login)
```bash
python ig_followers_export.py --accounts https://www.instagram.com/instagram --max-records 100 --out followers.csv
```

### 3. Bulk Instagram Profile Bios & Follower Audit
```bash
python ig_profile_audit.py --accounts https://www.instagram.com/instagram/ skool --out profiles.csv
```

### 4. Export Instagram Post & Reel Comments for Sentiment / Giveaways
```bash
python ig_comments_export.py --posts https://www.instagram.com/reel/DIPiUp-RSTD/ --max-comments 100 --out comments.csv
```

---

## Apify MCP Server Config (All 4 Tools)

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?tools=devil_port369-owner/tiktok-profile-scraper,devil_port369-owner/instagram-follower,devil_port369-owner/instagram-complete-profile-scraper-ppr,devil_port369-owner/instagram-comments-scraper"
    }
  }
}
```

## Related Open-Source Tools
* **[Instagram Email & Phone Contact Extractor](https://apify.com/devil_port369-owner/instagram-email-phone-scraper-pay-per-result)** — Enrich handles with verified public emails & phone numbers.
* **[Bulk Email Verifier & Deliverability Checker](https://apify.com/devil_port369-owner/email-verifier)** — Verify outreach lists from $0.95/1K.

MIT License.
