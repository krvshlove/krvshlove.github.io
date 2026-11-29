import requests
import re

URL = "https://yastatic-net.ru/s3/music-frontend-static/music/v4.1780.1/_next/static/chunks/app/(product)/(core)/(app)/artist/%5BartistId%5D/page-79020b04db787ce0.js"

headers = {
    "User-Agent": "Mozilla/5.0 Chrome/120.0.0.0 Safari/537.36"
}

print("Downloading artist page JavaScript...")

response = requests.get(URL, headers=headers, timeout=30)

print("STATUS:", response.status_code)
response.raise_for_status()

js = response.text

print("FILE SIZE:", len(js))

keywords = [
    "artist",
    "albums",
    "releases",
    "release",
    "tracks",
    "cover",
    "api",
    "getArtist",
    "getAlbums",
    "getArtistAlbums"
]

for keyword in keywords:
    matches = list(re.finditer(keyword, js, re.I))
    print(f"\n===== {keyword}: {len(matches)} matches =====")

    for match in matches[:3]:
        start = max(0, match.start() - 300)
        end = min(len(js), match.end() + 600)
        print(js[start:end])
