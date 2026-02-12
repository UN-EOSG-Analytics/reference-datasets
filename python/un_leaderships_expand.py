"""
Enrich the baseline un_leaders.csv by scraping each leader's profile page
for their biographical text.

Reads:  data/output/un_leaders.csv
Writes: data/output/un_leaders_expanded.csv
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup

df = pd.read_csv("data/output/un_leaders.csv")

bios = []
for i, row in df.iterrows():
    bio = None
    if pd.notna(row["link"]):
        try:
            print(f"Scraping {i + 1}/{len(df)}: {row['link']}")
            resp = requests.get(
                row["link"], headers={"User-Agent": "Mozilla/5.0"}, timeout=10
            )
            soup = BeautifulSoup(resp.content, "html.parser")
            bio_field = soup.find("div", class_="field--name-body")
            if bio_field:
                bio = bio_field.get_text(strip=True)
        except Exception as e:
            print(f"  Error: {e}")
    bios.append(bio)

df["bio"] = bios
df.to_csv("data/output/un_leaders_expanded.csv", index=False)
print(f"\nEnriched {sum(b is not None for b in bios)}/{len(df)} leaders with bios")
