"""
Scrape the UN leadership team main listing page.
Does NOT follow individual profile links.

Writes: data/output/un_leaders.csv
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.un.org/sg/en/leadership-team"

response = requests.get(BASE_URL, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.content, "html.parser")

articles = soup.find_all("article", class_="node--type-global-leadership-profile")

leaders = []
for article in articles:
    link_tag = article.find("a", href=True)
    img_tag = article.find("img")

    headshot_url = (
        f"https://www.un.org{img_tag['src']}"
        if img_tag and img_tag.get("src")
        else None
    )
    headshot_original = None
    if headshot_url:
        # Anatomy of a Drupal Image Style URL:
        # /sites/default/files/styles/[image-style]/public/[original-path].jpg?h=HASH&itok=TOKEN
        headshot_original = headshot_url.split("?")[0].replace(
            "/styles/small_vertical/public/", "/"
        )

    profile_link = f"https://www.un.org{link_tag['href']}" if link_tag else None

    leaders.append(
        {
            "first_name": article.get("data-first-name"),
            "last_name": article.get("data-last-name"),
            "title": article.get("data-full-title"),
            "link": profile_link,
            "headshot": headshot_url,
            "headshot_original": headshot_original,
        }
    )

df = pd.DataFrame(leaders)
df.to_csv("data/output/un_leaders.csv", index=False)
print(f"Extracted {len(df)} leaders")
print(df.head(10))
