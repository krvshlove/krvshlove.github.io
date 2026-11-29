import requests
import uuid
import json

ARTIST_ID = "26848261"

url = f"https://api.music.yandex.ru/artists/{ARTIST_ID}/direct-albums"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Origin": "https://music.yandex.ru",
    "Referer": f"https://music.yandex.ru/artist/{ARTIST_ID}",
    "X-Requested-With": "XMLHttpRequest",
    "X-Retpath-Y": f"https://music.yandex.ru/artist/{ARTIST_ID}",
    "x-request-id": str(uuid.uuid4()),
    "x-yandex-music-client": "YandexMusicWebNext/1.0.0",
    "x-yandex-music-without-invocation-info": "1",
    "accept-language": "ru",
}

params = {
    "page": 0,
    "page-size": 50,
    "sort-by": "year",
}

print("Testing Yandex Music API...")
response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=30
)

print("HTTP STATUS:", response.status_code)
print("URL:", response.url)
print("CONTENT TYPE:", response.headers.get("Content-Type"))

if not response.ok:
    print("ERROR RESPONSE:")
    print(response.text[:2000])
    raise SystemExit(1)

try:
    data = response.json()
except Exception:
    print("Response is not valid JSON:")
    print(response.text[:2000])
    raise SystemExit(1)

print("TOP LEVEL KEYS:",
      list(data.keys()) if isinstance(data, dict) else type(data).__name__)

payload = data.get("result", data) if isinstance(data, dict) else data

if isinstance(payload, dict) and "albums" in payload:
    albums = payload["albums"]
elif isinstance(payload, list):
    albums = payload
else:
    print("Unexpected JSON structure:")
    print(json.dumps(data, ensure_ascii=False)[:3000])
    raise SystemExit(1)

print("ALBUM COUNT:", len(albums))

for album in albums[:10]:
    print("--------------------")
    print("TITLE:", album.get("title"))
    print("YEAR:", album.get("year"))
    print("ID:", album.get("id"))
    print("COVER:", album.get("coverUri"))
    print("RELEASE DATE:", album.get("releaseDate"))
