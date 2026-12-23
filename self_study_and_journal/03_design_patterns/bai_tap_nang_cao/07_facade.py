from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "07_facade.py"))

class Curtain:
    def close(self):
        return "Curtain closed"

class Cinema(base["HomeTheaterFacade"]):
    def watch_movie(self, movie):
        return [Curtain().close()] + super().watch_movie(movie)

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        self.assertEqual(Cinema().watch_movie("Interstellar")[0], "Curtain closed")
        self.assertEqual(Cinema().watch_movie("Interstellar")[-1], "Play Interstellar")

if __name__ == "__main__":
    unittest.main()
