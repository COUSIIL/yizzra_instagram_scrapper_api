
import sys
import json
from scraper import scrape_instagram_reels

if __name__ == "__main__":
    tag = sys.argv[1]
    limit = int(sys.argv[2])
    results = scrape_instagram_reels(keyword=tag, limit=limit)
    print(json.dumps(results, default=str))
