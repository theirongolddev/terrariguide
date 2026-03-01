#!/usr/bin/env python3
"""Scrape Terraria wiki using Firecrawl for comprehensive game data."""

import json
import os
from dotenv import load_dotenv
from firecrawl import FirecrawlApp

load_dotenv()

app = FirecrawlApp(api_key=os.getenv("FIRECRAWL_API_KEY"))

# Step 1: Map the wiki to discover key pages
print("=== MAPPING TERRARIA WIKI ===")
map_result = app.map("https://terraria.wiki.gg/wiki/Terraria", limit=200)

if isinstance(map_result, dict):
    urls = map_result.get('links', [])
elif isinstance(map_result, list):
    urls = map_result
else:
    urls = []
    print(f"Unexpected map result type: {type(map_result)}")
    print(f"Result: {str(map_result)[:500]}")

print(f"\nDiscovered {len(urls)} URLs")
for url in urls[:80]:
    print(f"  {url}")

# Save full URL list
with open("wiki_urls.json", "w") as f:
    json.dump({"urls": urls, "count": len(urls)}, f, indent=2)

print(f"\nFull URL list saved to wiki_urls.json")
