"""
test_serialization.py
Tests for serialization module.
"""
import json
import os
import serialization
import tempfile

from helpers import TemporaryProjectTestCase
from unittest import TestCase, main
from unittest.mock import patch


class TestWriteFile(TestCase):
    """
    Tests for write_file.
    """
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        self.directory = directory.name
        self.path = os.path.join(self.directory, "2026.json")


    def read(self) -> str:
        with open(self.path, "r", encoding="utf-8") as file:
            return file.read()


    def test_create_file(self):
        serialization.write_file(self.path, "Gojira")

        self.assertEqual(self.read(), "Gojira")
        self.assertEqual(os.listdir(self.directory), ["2026.json"])


    def test_replace_content(self):
        serialization.write_file(self.path, "Previous & Longer Content")
        serialization.write_file(self.path, "New Content")

        self.assertEqual(self.read(), "New Content")


    def test_failure_keeps_previous_content(self):
        serialization.write_file(self.path, "Previous Content")

        with patch("serialization.os.replace", side_effect=OSError):
            with self.assertRaises(OSError):
                serialization.write_file(self.path, "New Content")

        self.assertEqual(self.read(), "Previous Content")
        self.assertEqual(os.listdir(self.directory), ["2026.json"])


class TestUpdateIndex(TemporaryProjectTestCase):
    """
    Tests for update_index.
    """
    def create(self, *names: str) -> None:
        for name in names:
            with open(os.path.join(self.exports, name), "w", encoding="utf-8") as file:
                file.write("{}")


    def read_years(self) -> list:
        with open(os.path.join(self.exports, "index.json"), "r", encoding="utf-8") as file:
            return json.load(file)["years"]


    def test_ignore_other_files(self):
        self.create("2026.json", "notes.json", "backup-2024.json", "2025.json.tmp", "2023.txt")

        serialization.update_index(2026)

        self.assertEqual(self.read_years(), [2026])


    def test_sort_years(self):
        names = ["2026.json", "2024.json", "2025.json"]

        # Forced Order
        with patch("serialization.os.listdir", return_value=names):
            serialization.update_index(2026)

        self.assertEqual(self.read_years(), [2024, 2025, 2026])


    def test_rebuild_existing_index(self):
        self.create("2025.json")
        serialization.update_index(2025)

        os.remove(os.path.join(self.exports, "2025.json"))
        self.create("2026.json")
        serialization.update_index(2026)

        self.assertEqual(self.read_years(), [2026])


    def test_no_export(self):
        serialization.update_index(2026)

        self.assertEqual(self.read_years(), [])


class TestExportStatistics(TemporaryProjectTestCase):
    """
    Tests for export_statistics.
    """
    def export(self, year: str = "2026", **overrides) -> dict:
        """
        Exports empty statistics, except for the given ones, and returns the JSON.
        """
        data = {
            "titles": [],
            "artists": [],
            "genres": [],
            "albums": [],
            "items": {
                "total_unique_titles": 0,
                "total_unique_artists": 0,
                "total_unique_genres": 0,
                "total_unique_albums": 0,
            },
            "counts": {
                "average_daily_count": 0,
                "average_monthly_count": 0,
                "total_count": 0,
            },
            "durations": {
                "average_daily_duration": 0,
                "average_monthly_duration": 0,
                "total_duration": 0,
            },
            "months": {
                "monthly_top_artist": [],
                "monthly_total": [],
                "daily_average": [],
            },
            "days": {
                "daily_top_artist": [],
                "daily_total": [],
            },
        }

        data.update(overrides)

        serialization.export_statistics(year=year, **data)

        return self.read_json(f"{year}.json")


    def test_calendar_days(self):
        for year, february in (("2026", 28), ("2028", 29)):
            with self.subTest(year):
                months = self.export(year)["calendar"]["months"]

                self.assertEqual(len(months), 12)
                self.assertEqual(len(months["02"]["days"]), february)


    def test_summary_durations_in_minutes(self):
        result = self.export(durations={
            "average_daily_duration": 336,
            "average_monthly_duration": 504,
            "total_duration": 1008,
        })

        self.assertEqual(
            result["summary"]["durations"],
            {"average_daily_duration": 6, "average_monthly_duration": 8, "total_duration": 17},
        )


    def test_top_artists_in_minutes(self):
        result = self.export(artists=[{"artist": "Metallica", "length": 515}])

        self.assertEqual(result["top"]["artists"], [{"artist": "Metallica", "duration": 9}])


    def test_day_is_placed_in_calendar(self):
        result = self.export(days={
            "daily_top_artist": [{"artist": "Leprous", "duration": 433, "day": "2026-03-05"}],
            "daily_total": [{"count": 2, "duration": 601, "day": "2026-03-05"}],
        })

        self.assertEqual(
            result["calendar"]["months"]["03"]["days"]["05"],
            {"top_artist": "Leprous", "duration": 7, "total_count": 2, "total_duration": 10},
        )


    def test_month_is_placed_in_calendar(self):
        result = self.export(months={
            "monthly_top_artist": [{"artist": "Leprous", "duration": 433, "month": "2026-03"}],
            "monthly_total": [{"count": 2, "duration": 601, "month": "2026-03"}],
            "daily_average": [{"average_daily_count": 2.7, "average_daily_duration": 601.0, "month": "2026-03"}],
        })

        self.assertEqual(
            result["calendar"]["months"]["03"]["summary"],
            {
                "top_artist": "Leprous",
                "duration": 7,
                "total_count": 2,
                "total_duration": 10,
                "average_daily_count": 3,
                "average_daily_duration": 10,
            },
        )


    def test_average_count_is_rounded(self):
        result = self.export(counts={
            "average_daily_count": 2.7,
            "average_monthly_count": 2.7,
            "total_count": 27,
        })

        self.assertEqual(result["summary"]["counts"]["average_daily_count"], 3)


if __name__ == "__main__":
    main()
