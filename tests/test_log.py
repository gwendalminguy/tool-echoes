"""
test_log.py
Integration tests for the log script.
"""
import log
import os
import tempfile

from helpers import (
    SONG_B,
    SONG_C,
)

from helpers import TemporaryDatabaseTestCase, history
from unittest import main
from unittest.mock import patch

KEYS = ("title", "artist", "album", "year", "genre", "duration")


class TestLog(TemporaryDatabaseTestCase):
    """
    Tests for the logging of the current track.
    """
    def setUp(self):
        super().setUp()

        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        source = os.path.join(directory.name, "core")

        os.makedirs(source)

        patcher = patch.object(log, "__file__", os.path.join(source, "log.py"))
        patcher.start()

        self.addCleanup(patcher.stop)


    def play(self, *tracks) -> None:
        """
        Runs the script once per track, as if it was playing (None: nothing).
        """
        for track in tracks:
            song = None if track is None else dict(zip(KEYS, track))

            with patch("log.get_listen", return_value=song):
                log.main()


    def test_logs_current_track(self):
        self.play(SONG_B)

        self.assertEqual(history(), [SONG_B])


    def test_same_track_logged_once(self):
        self.play(SONG_B, SONG_B)

        self.assertEqual(history(), [SONG_B])


    def test_track_played_again_after_another(self):
        self.play(SONG_B, SONG_C, SONG_B)

        self.assertEqual(history(), [SONG_B, SONG_C, SONG_B])


    def test_nothing_playing(self):
        self.play(None)

        self.assertEqual(history(), [])


if __name__ == "__main__":
    main()
