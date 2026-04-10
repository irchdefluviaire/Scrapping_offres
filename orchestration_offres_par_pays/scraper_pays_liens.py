from bs4 import BeautifulSoup
import pandas as pd

html = """
PASTE_YOUR_HTML_HERE
"""

soup = BeautifulSoup(html, "html.parser")
rows = []

for a in soup.select("li > a[href]"):
    href = a.get("href", "").strip()
    spans = [s.get_text(" ", strip=True) for s in a.find_all("span")]
    country = spans[-1] if spans else ""
    rows.append({
        "pays": country,
        "lien": href
    })

df = pd.DataFrame(rows).drop_duplicates().reset_index(drop=True)
print(df)
df.to_csv("pays_liens_emploi.csv", index=False, encoding="utf-8-sig")
