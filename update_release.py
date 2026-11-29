import requests
import re
from urllib.parse import urljoin

URL = "https://music.yandex.ru/artist/26848261"

headers = {
    "User-Agent": "Mozilla/5.0 Chrome/120.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=headers, timeout=30)
response.raise_for_status()

page = response.text

scripts = re.findall(
    r'<script[^>]+src=["\']([^"\']+)',
    page,
    re.I
)

print("FOUND JS FILES:", len(scripts))

for script in scripts:
    full_url = urljoin(URL, script)
    print(full_url)
