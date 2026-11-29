import requests
import re

URL = "https://music.yandex.ru/artist/26848261"

headers = {
    "User-Agent": "Mozilla/5.0",
}

response = requests.get(URL, headers=headers, timeout=30)

print("HTTP STATUS:", response.status_code)
print("HTML SIZE:", len(response.text))

html = response.text

keywords = [
    "preloadedAlbums",
    "preloadedArtist",
    "directAlbums",
    "discographyAlbums",
    "albumId",
]

for keyword in keywords:
    print(f"{keyword}: {html.find(keyword)}")

print("\n--- PRELOADED ALBUMS CONTEXT ---")

for match in re.finditer("preloadedAlbums", html):
    start = max(0, match.start() - 300)
    end = min(len(html), match.start() + 2500)
    print(html[start:end])
    print("\n--- NEXT MATCH ---\n")
