from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "08_observer.py"))

class Archive(base["Observer"]):
    def __init__(self):
        self.videos = []

    def update(self, video):
        self.videos.append(video)
        return f"Archived: {video}"

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        channel = base["Channel"]()
        archive = Archive()
        channel.subscribe(archive)
        self.assertEqual(channel.upload_video("OOP"), ["Archived: OOP"])
        self.assertEqual(archive.videos, ["OOP"])
        channel.unsubscribe(archive)
        self.assertEqual(channel.upload_video("SOLID"), [])

if __name__ == "__main__":
    unittest.main()
