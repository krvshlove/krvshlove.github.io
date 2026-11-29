
import json
from ytmusicapi import YTMusic

CHANNEL_ID = "UCNgNnBepUZB74AhxBlZ09UQ"

def main():
    yt = YTMusic()

    artist = yt.get_artist(CHANNEL_ID)

    print("ARTIST:", artist.get("name"))

    for section in ("albums", "singles"):
        print(f"\n========== {section.upper()} ==========")

        data = artist.get(section) or {}

        print("BROWSE ID:", data.get("browseId"))
        print("PARAMS:", data.get("params"))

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

        print("RELEASE COUNT:", len(items))

        for item in items:
            print(json.dumps({
                "title": item.get("title"),
                "year": item.get("year"),
                "browseId": item.get("browseId"),
                "thumbnails": item.get("thumbnails")
            }, ensure_ascii=False))

if __name__ == "__main__":
    main()
