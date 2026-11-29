import requests
import re

BASE = "https://music.yandex.ru/artist/26848261"

headers = {
    "User-Agent": "Mozilla/5.0 Chrome/120.0.0.0 Safari/537.36"
}

html = requests.get(BASE, headers=headers, timeout=30).text

scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)', html)

if not scripts:
    print("No scripts found")
    raise SystemExit

for url in scripts:
    if url.startswith("/"):
        url = "https://music.yandex.ru" + url
    elif url.startswith("//"):
        url = "https:" + url

    try:
        response = requests.get(url, headers=headers, timeout=20)
        js = response.text
    except Exception:
        continue

    if "getArtist" in js or "getIds" in js:
        print("\nFOUND:", url)
        print("SIZE:", len(js))

        for keyword in ["getArtist", "getIds"]:
            for match in list(re.finditer(keyword, js))[:5]:
                start = max(0, match.start() - 700)
                end = min(len(js), match.end() + 1200)
                print(f"\n--- {keyword} ---")
                print(js[start:end])
