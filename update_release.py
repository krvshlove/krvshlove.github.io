
import json
from pathlib import Path
from datetime import datetime, timezone

from ytmusicapi import YTMusic

CHANNEL_ID = "UCNgNnBepUZB74AhxBlZ09UQ"
ARTIST_URL = "https://music.yandex.ru/artist/26848261"

RELEASE_FILE = Path("release.json")


def main():
    print("Connecting to YouTube Music...")

    yt = YTMusic()
    artist = yt.get_artist(CHANNEL_ID)

    releases = []

    for section in ("albums", "singles"):
        print(f"Loading section: {section}")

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

            if title and cover:
                release = {
                    "title": title,
                    "year": str(year or ""),
                    "cover": cover,
                    "type": "Album" if section == "albums" else "Single",
                    "browse_id": item.get("browseId") or "",
                }

                if release not in releases:
                    releases.append(release)

    if not releases:
        raise RuntimeError(
            "No releases found. release.json was not changed."
        )

    print("\n========== ALL FOUND RELEASES ==========")

    for index, item in enumerate(releases, 1):
        print(f"{index}. {item['title']} — {item['year']}")

    print("========================================\n")

    # YouTube Music currently returns newest releases first.
    latest = releases[0]

    if not latest.get("title") or not latest.get("cover"):
        raise RuntimeError(
            "First release has incomplete data. "
            "release.json was not changed."
        )

    result = {
        "title": latest["title"],
        "cover": latest["cover"],
        "year": latest["year"],
        "type": latest["type"],
        "url": ARTIST_URL,
        "yt_url": (
            f"https://music.youtube.com/browse/{latest['browse_id']}"
            if latest["browse_id"] else ""
        ),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    RELEASE_FILE.write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print("Selected latest release:", latest["title"])
    print("Cover:", latest["cover"])
    print("release.json updated successfully")


if __name__ == "__main__":
    main()
