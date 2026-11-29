import requests
import re
import html

URL = "https://music.yandex.ru/artist/26848261"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
}

response = requests.get(URL, headers=headers, timeout=30)
response.raise_for_status()

page = html.unescape(response.text)

print("STATUS:", response.status_code)

matches = list(re.finditer(r"__STATE_PATCHES__", page))
print("STATE PATCHES FOUND:", len(matches))

for i, match in enumerate(matches[:10]):
    start = max(0, match.start() - 500)
    end = min(len(page), match.start() + 5000)

    print(f"\n========== PATCH {i + 1} ==========")
    print(page[start:end])

print("\n========== END ==========")
