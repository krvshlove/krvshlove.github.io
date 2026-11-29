import requests
import re

URL = "https://music.yandex.ru/artist/26848261"

headers = {
    "User-Agent": "Mozilla/5.0"
}

html = requests.get(URL, headers=headers, timeout=30).text

scripts = re.findall(
    r'<script[^>]+src=["\']([^"\']+\.js[^"\']*)',
    html
)

keywords = [
    "artistsResource",
    "class ArtistsResource",
    "getArtistTrackIds:",
    "getArtistTrackIds(",
    "getInfo:",
    "getArtistSkeleton:"
]

for src in scripts:
    if src.startswith("//"):
        src = "https:" + src
    elif src.startswith("/"):
        src = "https://music.yandex.ru" + src

    try:
        response = requests.get(src, headers=headers, timeout=20)
        js = response.text
    except Exception:
        continue

    found = []

    for keyword in keywords:
        start = 0
        while True:
            pos = js.find(keyword, start)
            if pos == -1:
                break

            found.append((keyword, pos))
            start = pos + len(keyword)

    if found:
        print("\n========== FILE ==========")
        print(src)
        print("SIZE:", len(js))

        for keyword, pos in found[:5]:
            print(f"\n--- {keyword} ---")
            print(js[max(0, pos - 1200):pos + 2200])
