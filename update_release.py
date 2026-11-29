import requests
import re

URL = "https://music.yandex.ru/artist/26848261"

HEADERS = {
    "User-Agent": "Mozilla/5.0 Chrome/120.0.0.0 Safari/537.36"
}

html = requests.get(URL, headers=HEADERS, timeout=30).text
scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)', html)

keywords = [
    "getArtistTrackIds",
    "getArtistAlbums",
    "getAlbumsByArtist",
    "getArtistReleases",
    "getInfo"
]

for url in scripts:
    if url.startswith("//"):
        url = "https:" + url
    elif url.startswith("/"):
        url = "https://music.yandex.ru" + url

    try:
        response = requests.get(url, headers=HEADERS, timeout=20)
        js = response.text
    except Exception:
        continue

    found = []

    for keyword in keywords:
        matches = list(re.finditer(keyword, js, re.I))
        if matches:
            found.append((keyword, matches))

    if not found:
        continue

    print("\n\n========== FILE ==========")
    print(url)
    print("SIZE:", len(js))

    for keyword, matches in found:
        print(f"\n--- {keyword}: {len(matches)} matches ---")

        for match in matches[:2]:
            start = max(0, match.start() - 1000)
            end = min(len(js), match.end() + 1500)
            print(js[start:end])
