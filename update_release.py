import json
from datetime import datetime, timezone
from yandex_music import Client

ARTIST_ID = "26848261"

def main():
    client = Client().init()
    info = client.artists_brief_info(ARTIST_ID)
    releases = getattr(info, "last_releases", None) or []
    if not releases:
        # Fallback to artist albums if brief-info has no last_release list
        albums = client.artists_direct_albums(ARTIST_ID, page=0, page_size=10)
        releases = getattr(albums, "albums", None) or []
    if not releases:
        raise RuntimeError("No releases found in artist response")

    album = releases[0]
    cover = getattr(album, "cover", None)
    cover_uri = getattr(cover, "uri", None) if cover else None
    cover_url = (cover_uri.replace("%%", "600x600") if cover_uri else "")

    data = {
        "title": getattr(album, "title", "Latest release"),
        "cover": cover_url,
        "url": f"https://music.yandex.ru/album/{getattr(album, 'id', '')}",
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    with open("release.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
