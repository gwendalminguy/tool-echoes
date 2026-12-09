"""
test_analyze.py
Tests for analyze module.
"""
import analyze
import database

from helpers import (
    SONG_A_1,
    SONG_A_2,
    SONG_B,
    SONG_C,
    SONG_D,
    SONG_E_1,
    SONG_E_2,
)

from helpers import TemporaryDatabaseTestCase, add_listen, as_tuples
from unittest import main


class TestYearFilter(TemporaryDatabaseTestCase):
    """
    Tests for the selection of a year.
    """
    def test_year_inner_boundaries_inclusion(self):
        add_listen(SONG_C, "2026-01-01 00:00:00")
        add_listen(SONG_C, "2026-12-31 23:59:59")

        self.assertEqual(analyze.total_count("2026"), 2)


    def test_year_outer_boundaries_exclusion(self):
        add_listen(SONG_C, "2025-12-31 23:59:59")
        add_listen(SONG_C, "2027-01-01 00:00:00")

        self.assertEqual(analyze.total_count("2026"), 0)


    def test_year_data(self):
        add_listen(SONG_C)

        self.assertTrue(analyze.check_data("2026"))
        self.assertFalse(analyze.check_data("2025"))


class TestTopsCounts(TemporaryDatabaseTestCase):
    """
    Tests for tops and counts.
    """
    def test_top_titles_same_title_different_artist(self):
        add_listen(SONG_A_1)
        add_listen(SONG_A_1)
        add_listen(SONG_A_2)

        self.assertEqual(
            as_tuples(analyze.top_titles("2026", 25)),
            [("Moon", "Leprous", 2), ("Moon", "Borknagar", 1)],
        )

        self.assertEqual(analyze.total_unique_titles("2026"), 2)


    def test_top_albums_same_album_different_artist(self):
        add_listen(SONG_E_1)
        add_listen(SONG_E_2)

        self.assertEqual(
            as_tuples(analyze.top_albums("2026", 25)),
            [("Shining", "Shining", 508), ("Shining", "Swallow the Sun", 289)],
        )

        self.assertEqual(analyze.total_unique_albums("2026"), 2)


    def test_top_albums_duration_ranking(self):
        add_listen(SONG_C)
        add_listen(SONG_C)
        add_listen(SONG_B)

        self.assertEqual(
            as_tuples(analyze.top_albums("2026", 25)),
            [("Master Of Puppets", "Metallica", 515), ("Paranoid", "Black Sabbath", 336)],
        )


    def test_top_artists_duration_ranking(self):
        add_listen(SONG_C)
        add_listen(SONG_C)
        add_listen(SONG_B)

        self.assertEqual(
            as_tuples(analyze.top_artists("2026", 25)),
            [("Metallica", 515), ("Black Sabbath", 336)],
        )

        self.assertEqual(analyze.total_unique_artists("2026"), 2)


    def test_top_artists_limit(self):
        add_listen(SONG_B)
        add_listen(SONG_A_1)
        add_listen(SONG_C)

        self.assertEqual(
            as_tuples(analyze.top_artists("2026", 2)),
            [("Metallica", 515), ("Leprous", 433)],
        )


    def test_top_genres_across_artists(self):
        add_listen(SONG_C)
        add_listen(SONG_D)
        add_listen(SONG_B)

        self.assertEqual(
            as_tuples(analyze.top_genres("2026", 25)),
            [("Thrash Metal", 515), ("Heavy Metal", 418)],
        )

        self.assertEqual(analyze.total_unique_genres("2026"), 2)


class TestAveragesTotals(TemporaryDatabaseTestCase):
    """
    Tests for the averages and totals.
    """
    def setUp(self):
        super().setUp()

        add_listen(SONG_C, "2025-06-15 12:00:00")
        add_listen(SONG_C, "2026-01-01 12:00:00")
        add_listen(SONG_C, "2026-01-01 12:00:00")
        add_listen(SONG_C, "2026-01-03 12:00:00")
        add_listen(SONG_C, "2026-03-05 12:00:00")
        add_listen(SONG_C, "2026-03-05 12:00:00")
        add_listen(SONG_C, "2026-03-05 12:00:00")


    def test_total_count(self):
        self.assertEqual(
            analyze.total_count("2026"),
            6,
        )


    def test_total_duration(self):
        self.assertEqual(
            analyze.total_duration("2026"),
            1008,
        )


    def test_average_daily_count(self):
        self.assertEqual(
            analyze.average_daily_count("2026"),
            2,
        )


    def test_average_daily_duration(self):
        self.assertEqual(
            analyze.average_daily_duration("2026"),
            336,
        )


    def test_average_monthly_count(self):
        self.assertEqual(
            analyze.average_monthly_count("2026"),
            3,
        )


    def test_average_monthly_duration(self):
        self.assertEqual(
            analyze.average_monthly_duration("2026"),
            504,
        )


    def test_monthly_total(self):
        self.assertEqual(
            as_tuples(analyze.monthly_total("2026")),
            [(3, 504, "2026-01"), (3, 504, "2026-03")],
        )


    def test_daily_total(self):
        self.assertEqual(
            as_tuples(analyze.daily_total("2026")),
            [(2, 336, "2026-01-01"), (1, 168, "2026-01-03"), (3, 504, "2026-03-05")],
        )


    def test_daily_average(self):
        self.assertEqual(
            as_tuples(analyze.daily_average("2026")),
            [(1.5, 252, "2026-01"), (3, 504, "2026-03")],
        )


class TestTopArtistPeriod(TemporaryDatabaseTestCase):
    """
    Tests for the daily/monthly top artists.
    """
    def test_one_top_artist_per_month(self):
        add_listen(SONG_B, "2026-01-10 12:00:00")
        add_listen(SONG_C, "2026-01-11 12:00:00")
        add_listen(SONG_A_1, "2026-02-10 12:00:00")

        self.assertEqual(
            as_tuples(analyze.monthly_top_artist("2026")),
            [("Metallica", 515, "2026-01"), ("Leprous", 433, "2026-02")],
        )


    def test_one_top_artist_per_day(self):
        add_listen(SONG_C, "2026-01-10 12:00:00")
        add_listen(SONG_C, "2026-01-10 13:00:00")
        add_listen(SONG_B, "2026-01-10 14:00:00")
        add_listen(SONG_A_1, "2026-01-11 12:00:00")

        self.assertEqual(
            as_tuples(analyze.daily_top_artist("2026")),
            [("Metallica", 515, "2026-01-10"), ("Leprous", 433, "2026-01-11")],
        )


if __name__ == "__main__":
    main()
