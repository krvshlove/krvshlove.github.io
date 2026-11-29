
import requests
import re
import html

ARTIST_URL = "https://music.yandex.ru/artist/26848261"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
}

def main():
    response = requests.get(ARTIST_URL, headers=headers, timeout=30)
    print("STATUS:", response.status_code)
    print("FINAL URL:", response.url)
    print("HTML SIZE:", len(response.text))

    page = html.unescape(response.text)

    print("\n--- PAGE TITLE ---")
    title = re.search(r"<title[^>]*>(.*?)</title>", page, re.I | re.S)
    print(title.group(1).strip() if title else "Not found")

    print("\n--- META TAGS ---")
    for tag in re.findall(r"<meta\b[^>]*>", page, re.I):
        if any(x in tag.lower() for x in ["og:", "description"]):
            print(tag[:1000])

    print("\n--- RELEASE DATA ---")
    keywords = ["last_releases", "lastReleases", "albums", "releaseDate"]
    for keyword in keywords:
        positions = [m.start() for m in re.finditer(keyword, page, re.I)]
        print(f"\n{keyword}: {len(positions)} matches")
        for pos in positions[:2]:
            print(page[max(0, pos-250):pos+700])

if __name__ == "__main__":
    main()
