import requests
import re

URL = "https://music.yandex.ru/artist/26848261/releases"

response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)

html = response.text

print("HTTP STATUS:", response.status_code)
print("FINAL URL:", response.url)
print("HTML SIZE:", len(html))

for keyword in [
    "preloadedAlbums",
    "albumId",
    "releaseDate",
    "coverUri",
    "discography",
    "direct-albums",
]:
    print(f"{keyword}: {html.find(keyword)}")

print("\n--- ALBUM DATA MATCHES ---")

for keyword in ["coverUri", "releaseDate", "albumId"]:
    matches = list(re.finditer(keyword, html))
    for match in matches[:3]:
        start = max(0, match.start() - 300)
        end = min(len(html), match.start() + 1000)
        print(f"\nKEYWORD: {keyword}")
        print(html[start:end])
