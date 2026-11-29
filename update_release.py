import requests

ARTIST_ID = "26848261"

BASE = f"https://api.music.yandex.ru/artists/{ARTIST_ID}"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Origin": "https://music.yandex.ru",
    "Referer": f"https://music.yandex.ru/artist/{ARTIST_ID}",
}

tests = [
    ("safe-direct-albums", {
        "page": 0,
        "page-size": 50,
        "sort-by": "year",
    }),
    ("safe-direct-albums", {
        "sort-order": "desc",
        "limit": 10,
    }),
]

for endpoint, params in tests:
    url = f"{BASE}/{endpoint}"

    print("\n========================")
    print("TEST:", endpoint)
    print("PARAMS:", params)

    try:
        r = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=25
        )

        print("STATUS:", r.status_code)
        print("URL:", r.url)
        print("CONTENT TYPE:", r.headers.get("Content-Type"))
        print("RESPONSE:", r.text[:1500])

    except Exception as e:
        print("ERROR:", str(e))
