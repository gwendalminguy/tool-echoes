"""
management.py
Module containing functions to manage the history database.
"""
import subprocess

from database import execute, fetch_all
from datetime import datetime
from typing import TypedDict

class Song(TypedDict):
    title: str
    artist: str
    album: str
    year: int
    genre: str
    duration: int


def initialize_history() -> None:
    """
    Creates the listen table in the history database if it does not exist.
    """
    execute("""
        CREATE TABLE IF NOT EXISTS listen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            artist TEXT,
            album TEXT,
            year INTEGER,
            genre TEXT,
            date DATETIME DEFAULT CURRENT_TIMESTAMP,
            duration INTEGER
        )
    """)


def delete_history() -> None:
    """
    Drops the listen table, erasing the whole listening history.
    """
    execute("""
        DROP TABLE IF EXISTS listen
    """)


def get_listen() -> Song | None:
    """
    Gets the track currently playing in Apple Music, using AppleScript.

    Return: dictionary (title, artist, album, year, genre, duration in seconds),
    or None if nothing is playing or Apple Music cannot be reached.
    """
    applescript = """
    if application "Music" is running then
        tell application "Music"
            if player state is playing then
                set trackName to get name of current track
                set artistName to get album artist of current track
                set albumName to get album of current track
                set albumYear to get year of current track
                set trackGenre to get genre of current track
                set trackDuration to get duration of current track
                return trackName & "|||" & artistName & "|||" & albumName & "|||" & albumYear & "|||" & trackGenre & "|||" & trackDuration
            end if
        end tell
    end if
    """

    try:
        result = subprocess.run(
            ["osascript", "-e", applescript],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None

    items = result.stdout.strip().split("|||")

    if result.returncode != 0 or len(items) != 6:
        return None

    try:
        return {
            "title": items[0],
            "artist": items[1],
            "album": items[2],
            "year": int(items[3]),
            "genre": items[4],
            "duration": int(items[5].split(",")[0]),
        }
    except ValueError:
        return None


def check_listen(song: Song) -> bool:
    """
    Checks if a song matches the last entry (title and artist) of the listen table.

    Return: True if it is the same song, False otherwise.
    """
    rows = fetch_all("""
        SELECT title, artist
        FROM listen
        ORDER BY id DESC
        LIMIT 1
    """)

    if not rows:
        return False

    last = (rows[0]["title"], rows[0]["artist"])

    return last == (song["title"], song["artist"])


def log_listen(
    title: str,
    artist: str,
    album: str,
    year: int,
    genre: str,
    duration: int,
) -> None:
    """
    Logs an entry in the listen table, dated with the current local time.
    """
    execute("""
        INSERT INTO listen (title, artist, album, year, genre, duration, date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (title, artist, album, year, genre, duration, datetime.now().isoformat(sep=" ", timespec="seconds")))
