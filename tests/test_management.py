"""
test_management.py
Tests for management module.
"""
import database
import management
import subprocess

from helpers import TemporaryDatabaseTestCase
from unittest import TestCase, main
from unittest.mock import patch

SONG_A = {"title": "Moon", "artist": "Leprous"}


def simulate_osascript(output: str, code: int = 0):
    """
    Builds the result subprocess.run would return for a given osascript output.
    """
    return subprocess.CompletedProcess(
        args=[],
        returncode=code,
        stdout=output + "\n",
    )


class TestGetListen(TestCase):
    """
    Tests for get_listen.
    """
    @patch("management.subprocess.run")
    def test_parse_track(self, run):
        cases = [
            (
                "Decimal Duration",
                ("Master of Puppets|||Metallica|||Master of Puppets|||1986|||Thrash Metal|||515,38", 0),
                ("Master of Puppets", "Metallica", "Master of Puppets", 1986, "Thrash Metal", 515),
            ),
            (
                "Integer Duration",
                ("Paranoid|||Black Sabbath|||Paranoid|||1970|||Heavy Metal|||168", 0),
                ("Paranoid", "Black Sabbath", "Paranoid", 1970, "Heavy Metal", 168),
            ),
            (
                "Non-ASCII Characters",
                ("♠|||Marilyn Manson|||The Golden Age Of Grotesque|||2003|||Industrial Metal|||275,9", 0),
                ("♠", "Marilyn Manson", "The Golden Age Of Grotesque", 2003, "Industrial Metal", 275),
            ),
            (
                "Apostrophes",
                ("Sun's Delusion|||Be'lakor|||Stone's Reach|||2009|||Melodic Death Metal|||550,1", 0),
                ("Sun's Delusion", "Be'lakor", "Stone's Reach", 2009, "Melodic Death Metal", 550),
            ),
        ]

        keys = ("title", "artist", "album", "year", "genre", "duration")

        for description, (output, code), values in cases:
            with self.subTest(description):
                run.return_value = simulate_osascript(
                    output=output,
                    code=code,
                )

                self.assertEqual(management.get_listen(), dict(zip(keys, values)))


    @patch("management.subprocess.run")
    def test_osascript_invalid(self, run):
        cases = [
            (
                "Wrong Return Code",
                ("Master of Puppets|||Metallica|||Master of Puppets|||1986|||Thrash Metal|||515,38", 1),
                None,
            ),
            (
                "Non-Numeric Year",
                ("Master of Puppets|||Metallica|||Master of Puppets|||Unknown|||Thrash Metal|||515,38", 0),
                None,
            ),
            (
                "Non-Numeric Duration",
                ("Master of Puppets|||Metallica|||Master of Puppets|||1986|||Thrash Metal|||Unknown", 0),
                None,
            ),
            (
                "Missing Field",
                ("Master of Puppets|||Metallica|||Master of Puppets|||1986|||Thrash Metal", 0),
                None,
            ),
            (
                "Extra Field",
                ("Master of Puppets|||Metallica|||Master of Puppets|||1986|||Thrash Metal|||515,38|||Extra", 0),
                None,
            ),
        ]

        for description, (output, code), values in cases:
            with self.subTest(description):
                run.return_value = simulate_osascript(
                    output=output,
                    code=code,
                )

                self.assertEqual(management.get_listen(), None)


    @patch("management.subprocess.run")
    def test_osascript_error(self, run):
        errors = (
            FileNotFoundError(),
            subprocess.TimeoutExpired("osascript", 10),
        )

        for error in errors:
            with self.subTest(type(error).__name__):
                run.side_effect = error

                self.assertIsNone(management.get_listen())


    @patch("management.subprocess.run")
    def test_nothing_playing(self, run):
        run.return_value = simulate_osascript("")

        self.assertIsNone(management.get_listen())


class TestCheckListen(TemporaryDatabaseTestCase):
    """
    Tests for check_listen.
    """
    def test_empty_history(self):
        self.assertFalse(management.check_listen(SONG_A))


    def test_last_entry_identical_full(self):
        management.log_listen("Moon", "Leprous", "The Congregation", 2015, "Progressive Metal", 433)

        self.assertTrue(management.check_listen(SONG_A))


    def test_last_entry_identical_title(self):
        management.log_listen("Moon", "Borknagar", "Fall", 2024, "Folk Black Metal", 352)

        self.assertFalse(management.check_listen(SONG_A))


    def test_last_entry_identical_artist(self):
        management.log_listen("Mirage", "Leprous", "Malina", 2017, "Progressive Metal", 408)

        self.assertFalse(management.check_listen(SONG_A))


    def test_last_entry_different(self):
        management.log_listen("Moon", "Leprous", "The Congregation", 2015, "Progressive Metal", 433)
        management.log_listen("Jhator", "Harakiri for The Sky", "Aokigahara", 2014, "Post-Black Metal", 400)

        self.assertFalse(management.check_listen(SONG_A))


if __name__ == "__main__":
    main()
