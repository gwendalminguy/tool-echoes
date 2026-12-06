"""
serialization.py
Module containing functions to serialize statistics from the history database.
"""
import calendar
import json
import os
import re
import shutil
import tempfile


def write_file(path, content) -> None:
    """
    Writes text in a file atomically: the file is either the previous version
    or the new one, never a partial write.
    """
    directory = os.path.dirname(path)
    file_descriptor, temp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")

    try:
        with os.fdopen(file_descriptor, "w", encoding="utf-8") as file:
            file.write(content)
            file.flush()
            os.fsync(file.fileno())
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, path)
    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def export_statistics(titles, artists, genres, albums, items, counts, durations, months, days, year):
    """
    Builds the statistics of a year and saves them in data/exports/<year>.json.

    Durations are converted from seconds to minutes. Every day of the year is
    present in the calendar, with zero values when there is no listen.
    """
    result = {
        "summary": {
            "items": {
                "total_unique_titles": items["total_unique_titles"],
                "total_unique_artists": items["total_unique_artists"],
                "total_unique_genres": items["total_unique_genres"],
                "total_unique_albums": items["total_unique_albums"],
            },
            "counts": {
                "average_daily_count": round(int(counts["average_daily_count"])),
                "average_monthly_count": round(int(counts["average_monthly_count"])),
                "total_count": counts["total_count"],
            },
            "durations": {
                "average_daily_duration": round(int(durations["average_daily_duration"]) / 60),
                "average_monthly_duration": round(int(durations["average_monthly_duration"]) / 60),
                "total_duration": round(int(durations["total_duration"]) / 60),
            },
        },

        "top": {
            "titles": [],
            "artists": [],
            "genres": [],
            "albums": [],
        },

        "calendar": {
            "months": {}
        }
    }

    # TOP
    for item in titles:
        result["top"]["titles"].append({
            "title": item["title"],
            "artist": item["artist"],
            "times": item["times"],
        })

    for item in artists:
        result["top"]["artists"].append({
            "artist": item["artist"],
            "duration": int(int(item["length"]) / 60),
        })

    for item in genres:
        result["top"]["genres"].append({
            "genre": item["genre"],
            "duration": int(int(item["length"]) / 60),
        })

    for item in albums:
        result["top"]["albums"].append({
            "album": item["album"],
            "artist": item["artist"],
            "duration": int(int(item["length"]) / 60),
        })

    # CALENDAR
    for i in range(12):
        month_key = f"{i + 1:02d}"

        result["calendar"]["months"][month_key] = {
            "summary": {
                "top_artist": None,
                "duration": 0,
                "total_count": 0,
                "total_duration": 0,
                "average_daily_count": 0,
                "average_daily_duration": 0,
            },
            "days": {}
        }

        days_in_month = calendar.monthrange(int(year), int(month_key))[1]

        for day in range(1, days_in_month + 1):
            day_key = f"{day:02d}"

            result["calendar"]["months"][month_key]["days"][day_key] = {
                "top_artist": None,
                "duration": 0,
                "total_count": 0,
                "total_duration": 0,
            }

    # MONTHS
    for i in range(len(months["monthly_total"])):
        month_key = months["monthly_total"][i]["month"][5:]

        result["calendar"]["months"][month_key]["summary"] = {
            "top_artist": months["monthly_top_artist"][i]["artist"],
            "duration": round(int(months["monthly_top_artist"][i]["duration"]) / 60),
            "total_count": int(months["monthly_total"][i]["count"]),
            "total_duration": round(int(months["monthly_total"][i]["duration"]) / 60),
            "average_daily_count": int(months["daily_average"][i]["average_daily_count"]),
            "average_daily_duration": round(int(months["daily_average"][i]["average_daily_duration"]) / 60),
        }

    # DAYS
    for i in range(len(days["daily_total"])):
        full_day = days["daily_total"][i]["day"]
        month_key = full_day[5:7]
        day_key = full_day[8:]

        result["calendar"]["months"][month_key]["days"][day_key] = {
            "top_artist": days["daily_top_artist"][i]["artist"],
            "duration": round(int(days["daily_top_artist"][i]["duration"]) / 60),
            "total_count": int(days["daily_total"][i]["count"]),
            "total_duration": round(int(days["daily_total"][i]["duration"]) / 60),
        }

    base = os.path.dirname(os.path.realpath(__file__))
    path = os.path.join(base, "..", "data", "exports")
    os.makedirs(path, exist_ok=True)

    write_file(
        os.path.join(path, f"{year}.json"),
        json.dumps(result, ensure_ascii=False, indent=4),
    )


def copy_statistics(year):
    """
    Copies <year>.json and index.json from data/exports/ to web/public/exports/,
    where the dashboard reads them.
    """
    base = os.path.dirname(os.path.realpath(__file__))
    src_path = os.path.join(base, "..", "data", "exports")
    dst_path = os.path.join(base, "..", "web", "public", "exports")
    os.makedirs(dst_path, exist_ok=True)

    files = [
        f"{year}.json",
        "index.json",
    ]

    for filename in files:
        src_file = os.path.join(src_path, filename)
        dst_file = os.path.join(dst_path, filename)
        
        if os.path.exists(src_file):
            with open(src_file, "r", encoding="utf-8") as file:
                write_file(dst_file, file.read())


def update_index(year):
    """
    Adds a year to data/exports/index.json (sorted, without duplicate),
    if the statistics file of that year exists.
    """
    base = os.path.dirname(os.path.realpath(__file__))
    path = os.path.join(base, "..", "data", "exports")
    os.makedirs(path, exist_ok=True)

    index_path = os.path.join(path, "index.json")
    year_path = os.path.join(path, f"{year}.json")
    
    year = int(year)

    data = {
        "years": []
    }

    if os.path.exists(year_path):
        if os.path.exists(index_path):
            with open(index_path, "r", encoding="utf-8") as file:
                try:
                    data = json.load(file)
                except json.JSONDecodeError:
                    pass

        if year not in data.get("years", []):
            data["years"].append(year)
            data["years"].sort()

        with open(index_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)


def show_statistics(titles, artists, genres, items, counts, durations):
    """
    Prints statistics in the terminal.
    """
    separator = "-" * 86

    print(separator)
    for item in titles:
        print(f"{item['artist']}: {item['title']}".ljust(75), f"({item['times']})".rjust(10))
    print(separator)
    for item in artists:
        minutes = int(item['length']) // 60
        print(f"{item['artist']}:".ljust(75), f"{minutes} minutes".rjust(10))
    print(separator)
    for item in genres:
        minutes = int(item['length']) // 60
        print(f"{item['genre']}:".ljust(75), f"{minutes} minutes".rjust(10))
    print(separator)

    print(f"{items['total_unique_titles']} total unique titles")
    print(f"{items['total_unique_artists']} total unique artists")
    print(f"{items['total_unique_genres']} total unique genres")
    print(f"{items['total_unique_albums']} total unique albums")

    print(f"{round(counts['average_daily_count'])} average daily count")
    print(f"{round(counts['average_monthly_count'])} average monthly count")
    print(f"{counts['total_count']} total count")

    print(f"{round(durations['average_daily_duration'] / 60)} average daily minutes")
    print(f"{round(durations['average_monthly_duration'] / 60)} average monthly minutes")
    print(f"{round(durations['total_duration'] / 60)} total minutes", end="\n\n")
