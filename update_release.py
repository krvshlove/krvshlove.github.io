
import requests
import re
import json
import html

ARTIST_ID = "26848261"
ARTIST_URL = f"https://music.yandex.ru/artist/{ARTIST_ID}"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
}

def main():
    print("Loading artist page...")

    response = requests.get(
        ARTIST_URL,
        headers=HEADERS,
        timeout=30
    )

    print("HTTP STATUS:", response.status_code)
    response.raise_for_status()

    page = html.unescape(response.text)

    print("HTML SIZE:", len(page))

    # Ищем основные данные страницы
    patterns = [
        r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>',
        r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',
        r'<script[^>]*type="application/json"[^>]*>(.*?)</script>',
    ]

    found = False

    for pattern in patterns:
        matches = re.findall(pattern, page, re.I | re.S)

        for match in matches:
            try:
                data = json.loads(match)
                print("\nJSON BLOCK FOUND")

                text = json.dumps(
                    data,
                    ensure_ascii=False
                )

                for keyword in [
                    "26848261",
                    "lastReleases",
                    "last_releases",
                    "albums",
                    "releaseDate",
                    "cover",
                    "title"
                ]:
                    positions = [
                        m.start()
                        for m in re.finditer(
                            re.escape(keyword),
                            text,
                            re.I
                        )
                    ]

                    print(f"\n{keyword}: {len(positions)} matches")

                    for pos in positions[:2]:
                        print(text[
                            max(0, pos - 250):
                            pos + 700
                        ])

                found = True

            except (json.JSONDecodeError, TypeError):
                continue

    if not found:
        print("\nNo embedded JSON blocks found.")

    # Ищем возможные данные об альбомах непосредственно в HTML
    print("\n--- HTML KEYWORD SEARCH ---")

    for keyword in [
        "26848261",
        "lastReleases",
        "last_releases",
        "albums",
        "releaseDate",
        "cover"
    ]:
        positions = [
            m.start()
            for m in re.finditer(
                re.escape(keyword),
                page,
                re.I
            )
        ]

        print(f"\n{keyword}: {len(positions)} matches")

        for pos in positions[:2]:
            print(page[
                max(0, pos - 250):
                pos + 700
            ])

    print("\nDIAGNOSTICS FINISHED")

if __name__ == "__main__":
    main()
