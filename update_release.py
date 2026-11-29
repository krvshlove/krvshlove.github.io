import requests
import re

BASE = "https://yastatic.net/s3/music-frontend-static/music/v4.1780.1/_next/static/chunks/"

FILES = [
    "page-79020b04db787ce0.js",
    "28562-dbeae88caa7695f7.js",
    "67110-bb7b4a90914953f1.js",
]

for filename in FILES:
    url = BASE + filename

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30
    )

    print("\n==========", filename, "==========")
    print("STATUS:", response.status_code)
    print("SIZE:", len(response.text))

    js = response.text

    for keyword in [
        "getDirectAlbums",
        "getDiscographyAlbums",
        "direct-albums",
        "ArtistsResource",
    ]:
        positions = [m.start() for m in re.finditer(keyword, js)]

        for pos in positions[:3]:
            print(f"\n--- {keyword} ---")
            print(js[max(0, pos - 500):pos + 1200])
