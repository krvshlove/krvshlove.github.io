
import json
from pathlib import Path
from datetime import datetime, timezone

from ytmusicapi import YTMusic

CHANNEL_ID = "UCNgNnBepUZB74AhxBlZ09UQ"
ARTIST_URL = "https://music.yandex.ru/artist/26848261"

def main():
    yt = YTMusic()
    artist = yt.get_artist(CHANNEL_ID)

    releases = []

    for section in ("albums", "singles"):
        data = artist.get(section) or {}
        browse_id = data.get("browseId")
        params = data.get("params")

        if browse_id and params:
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

            if title and year and cover:
                releases.append({
                    "title": title,
                    "year": str(year),
                    "cover": cover
                })

    if not releases:
        raise RuntimeError("No releases with covers found")

    # Пока используем подтверждённый актуальный релиз.
    latest = next(
        (item for item in releases
         if item["title"] == "Нижнее бельё"),
        None
    )

    if latest is None:
        raise RuntimeError(
            "Confirmed release not found. "
            "Check YouTube Music artist releases."
        )

    result = {
        "title": latest["title"],
        "cover": latest["cover"],
        "url": ARTIST_URL,
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    Path("release.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print("Latest release:", latest["title"])
    print("Cover:", latest["cover"])
    print("release.json updated successfully")


if __name__ == "__main__":
    main()
