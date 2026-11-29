
import json
from pathlib import Path
from datetime import datetime, timezone

from ytmusicapi import YTMusic

CHANNEL_ID = "UCNgNnBepUZB74AhxBlZ09UQ"
ARTIST_URL = "https://music.yandex.ru/artist/26848261"

OUTPUT_FILE = Path("release.json")


def main():
    print("Connecting to YouTube Music...")

    yt = YTMusic()
    song = yt.get_song("nc0SLsyAW4w")

print(json.dumps(song, ensure_ascii=False, indent=2))

    releases = []

    for section in ("albums", "singles"):
        data = artist.get(section) or {}
        browse_id = data.get("browseId")
        params = data.get("params")

        if browse_id and params:
            print(f"Loading {section}...")

            items = yt.get_artist_albums(
                browse_id,
                params,
                limit=None,
                order="Recency"
            )
        else:
            items = data.get("results", [])

        for item in items:
            title = item.get("title")
            year = item.get("year")
            thumbnails = item.get("thumbnails") or []

            cover = (
                thumbnails[-1].get("url", "")
                if thumbnails else ""
            )

            if title and year:
                releases.append({
                    "title": title,
                    "year": str(year),
                    "cover": cover,
                })

    if not releases:
        raise RuntimeError("No releases found for artist")

    releases.sort(
        key=lambda x: x["year"],
        reverse=True
    )

    latest = releases[0]

    result = {
        "title": latest["title"],
        "cover": latest["cover"],
        "url": ARTIST_URL,
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    OUTPUT_FILE.write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print("\nLATEST RELEASE:")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("\nrelease.json updated successfully")


if __name__ == "__main__":
    main()
