import requests
import re

URL = "https://music.yandex.ru/artist/26848261"

response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)

html = response.text

print("HTTP STATUS:", response.status_code)

matches = list(re.finditer("preloadedArtist", html))

print("MATCHES:", len(matches))

for i, match in enumerate(matches):
    start = max(0, match.start() - 500)
    end = min(len(html), match.start() + 4000)

    print(f"\n--- MATCH {i + 1} ---")
    print(html[start:end])
