"""
test_extract.py
Integration tests for the extract script.
"""
import extract
import json
import os
import serialization
import sys
import tempfile

from helpers import (
    SONG_B,
    SONG_C,
)

from helpers import TemporaryDatabaseTestCase, add_listen
from unittest import main
from unittest.mock import patch


class TestExtract(TemporaryDatabaseTestCase):
    """
    Tests for the whole extraction, from the database to the JSON files.
    """
    def setUp(self):
        super().setUp()

        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        # Temporary Project
        self.root = directory.name
        source = os.path.join(self.root, "core")

        os.makedirs(source)

        for patcher in (
            patch.object(serialization, "__file__", os.path.join(source, "serialization.py")),
            patch.object(sys, "argv", ["extract.py", "--year", "2026"]),
        ):
            patcher.start()

            self.addCleanup(patcher.stop)


    def read_json(self, *parts: str) -> dict:
        with open(os.path.join(self.root, *parts), "r", encoding="utf-8") as file:
            return json.load(file)


    def test_exports_statistics(self):
        add_listen(SONG_C, "2026-03-05 12:00:00")
        add_listen(SONG_C, "2026-03-05 13:00:00")
        add_listen(SONG_B, "2026-03-05 14:00:00")

        extract.main()

        result = self.read_json("data", "exports", "2026.json")
        month = result["calendar"]["months"]["03"]

        self.assertEqual(result["summary"]["counts"]["total_count"], 3)
        self.assertEqual(result["summary"]["durations"]["total_duration"], 14)
        self.assertEqual(
            result["top"]["titles"][0],
            {"title": "Paranoid", "artist": "Black Sabbath", "times": 2},
        )
        self.assertEqual(result["top"]["artists"][0], {"artist": "Metallica", "duration": 9})
        self.assertEqual(result["top"]["genres"][0], {"genre": "Thrash Metal", "duration": 9})
        self.assertEqual(
            result["top"]["albums"][0],
            {"album": "Master Of Puppets", "artist": "Metallica", "duration": 9},
        )
        self.assertEqual(
            month["summary"],
            {
                "top_artist": "Metallica",
                "duration": 9,
                "total_count": 3,
                "total_duration": 14,
                "average_daily_count": 3,
                "average_daily_duration": 14,
            },
        )
        self.assertEqual(
            month["days"]["05"],
            {"top_artist": "Metallica", "duration": 9, "total_count": 3, "total_duration": 14},
        )

        # Index & Copies
        self.assertEqual(self.read_json("data", "exports", "index.json"), {"years": [2026]})
        self.assertEqual(self.read_json("web", "public", "exports", "2026.json"), result)
        self.assertEqual(self.read_json("web", "public", "exports", "index.json"), {"years": [2026]})


    def test_no_data(self):
        with self.assertRaises(SystemExit):
            extract.main()

        self.assertFalse(os.path.exists(os.path.join(self.root, "data")))


if __name__ == "__main__":
    main()
