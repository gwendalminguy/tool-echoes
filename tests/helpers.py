"""
helpers.py
Shared tools for the tests.
"""
import database
import json
import management
import os
import serialization
import tempfile

from unittest import TestCase
from unittest.mock import patch

SONG_A_1 = ("Moon", "Leprous", "The Congregation", 2015, "Progressive Metal", 433)
SONG_A_2 = ("Moon", "Borknagar", "Fall", 2024, "Folk Black Metal", 352)
SONG_B = ("Master of Puppets", "Metallica", "Master Of Puppets", 1986, "Thrash Metal", 515)
SONG_C = ("Paranoid", "Black Sabbath", "Paranoid", 1970, "Heavy Metal", 168)
SONG_D = ("The Trooper", "Iron Maiden", "Piece of Mind", 1983, "Heavy Metal", 250)
SONG_E_1 = ("Avsändare Okänd", "Shining", "Shining", 2023, "Black Metal", 508)
SONG_E_2 = ("Charcoal Sky", "Swallow the Sun", "Shining", 2024, "Doom Metal", 289)


def add_listen(track: tuple, date: str = "2026-01-01 12:00:00") -> None:
    """
    Inserts a listen at a chosen date.
    """
    title, artist, album, year, genre, duration = track

    database.execute(
        query="""
            INSERT INTO listen (title, artist, album, year, genre, duration, date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        params=(title, artist, album, year, genre, duration, date),
    )


def as_tuples(rows) -> list:
    """
    Converts sqlite3.Row objects to tuples for easy comparison.
    """
    return [tuple(row) for row in rows]


def history() -> list:
    """
    Returns the logged listens, oldest first, without their date.
    """
    rows = database.fetch_all(
        "SELECT title, artist, album, year, genre, duration FROM listen ORDER BY rowid"
    )

    return as_tuples(rows)


class TemporaryDatabaseTestCase(TestCase):
    """
    Create an empty history database.
    """
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        # Test Database
        patcher = patch.object(database, "DB_PATH", os.path.join(directory.name, "test.db"))
        patcher.start()

        self.addCleanup(patcher.stop)

        management.initialize_history()


class TemporaryProjectTestCase(TestCase):
    """
    Base class redirecting the exports to a temporary project.
    """
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        # Fake Project
        source = os.path.join(directory.name, "core")
        self.exports = os.path.join(directory.name, "data", "exports")

        os.makedirs(source)
        os.makedirs(self.exports)

        patcher = patch.object(serialization, "__file__", os.path.join(source, "serialization.py"))
        patcher.start()

        self.addCleanup(patcher.stop)


    def read_json(self, name: str) -> dict:
        with open(os.path.join(self.exports, name), "r", encoding="utf-8") as file:
            return json.load(file)
