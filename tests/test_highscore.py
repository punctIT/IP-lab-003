import tempfile
import unittest
from pathlib import Path

from snake_game import highscore


class HighScoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "highscore"

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_file_means_zero(self):
        self.assertEqual(highscore.load(self.path), 0)

    def test_corrupt_file_means_zero(self):
        self.path.write_text("not a number", encoding="utf-8")
        self.assertEqual(highscore.load(self.path), 0)

    def test_save_keeps_the_best_score(self):
        self.assertEqual(highscore.save(30, self.path), 30)
        self.assertEqual(highscore.save(10, self.path), 30)
        self.assertEqual(highscore.load(self.path), 30)
        self.assertEqual(highscore.save(50, self.path), 50)
        self.assertEqual(highscore.load(self.path), 50)


if __name__ == "__main__":
    unittest.main()
