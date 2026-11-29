import requests
import re

URL = "https://music.yandex.ru/artist/26848261"

response = requests.get(URL, headers={
    "User-Agent": "Mozilla/5.0"
})

html = response.text

chunks = re.findall(
    r'https://[^"]+?\.js',
    html
)

chunks = list(dict.fromkeys(chunks))

print("FOUND JS FILES:", len(chunks))

for url in chunks:
    if "yastatic" not in url:
        continue

    try:
        r = requests.get(url, headers={
            "User-Agent": "Mozilla/5.0"
        }, timeout=20)

        if r.status_code != 200:
            continue

        js = r.text

        if "getDirectAlbums" in js or "direct-albums" in js:
            print("\nMATCH:", url)
            print("SIZE:", len(js))

            for keyword in ["getDirectAlbums", "direct-albums"]:
                for m in list(re.finditer(keyword, js))[:3]:
                    start = max(0, m.start() - 1000)
                    end = min(len(js), m.start() + 2000)
                    print("\n---", keyword, "---")
                    print(js[start:end])

    except Exception as e:
        print("ERROR:", e)
