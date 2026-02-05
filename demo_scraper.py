# demo_scraper.py
from scrape_and_analyze import process_url
import pandas as pd

urls = [
    "https://news.ycombinator.com/",
    "https://techcrunch.com/",
    "https://www.bbc.com/news"
]

results = []
for url in urls:
    print(f"Scraping {url} ...")
    r = process_url(url)
    results.append({
        "url": r["url"],
        "title": r["title"],
        "summary": r["summary"],
        "entities": "; ".join([f"{e['text']}|{e['label']}" for e in r["entities"]])
    })

df = pd.DataFrame(results)
df.to_csv("demo_results.csv", index=False)
print("Saved results to demo_results.csv")
