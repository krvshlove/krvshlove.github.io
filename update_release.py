import requests
import re

BASE = "https://music.yandex.ru/artist/26848261"

headers = {"User-Agent": "Mozilla/5.0"}

html = requests.get(BASE, headers=headers, timeout=30).text

scripts = re.findall(
    r'<script[^>]+src=["\']([^"\']+\.js[^"\']*)',
    html
)

keywords = [
    "getDirectAlbums",
    "getDiscographyAlbums",
    "getAlsoAlbums",
    "class ArtistsResource",
    "ArtistsResource",
    "artistsResource:"
]

for src in scripts:
    if src.startswith("//"):
        src = "https:" + src
    elif src.startswith("/"):
        src = "https://music.yandex.ru" + src

    try:
        js = requests.get(src, headers=headers, timeout=20).text
    except Exception:
        continue

    matches = []

    for word in keywords:
        start = 0
        while True:
            pos = js.find(word, start)
            if pos == -1:
                break
            matches.append((word, pos))
            start = pos + len(word)

    if matches:
        print("\n========== FILE ==========")
        print(src)
        print("SIZE:", len(js))

        for word, pos in matches[:8]:
            print(f"\n--- {word} ---")
            print(js[max(0, pos - 1800):pos + 2500])
