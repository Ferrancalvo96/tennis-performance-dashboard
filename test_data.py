import csv, unittest
from pathlib import Path
class Tests(unittest.TestCase):
    def test_join(self):
        root=Path(__file__).parent/"data"
        with open(root/"development.csv") as f: d=list(csv.DictReader(f))
        with open(root/"matches.csv") as f: m=list(csv.DictReader(f))
        self.assertEqual(len(d),36)
        self.assertEqual(len(m),36)
        self.assertEqual({r["player_id"] for r in d},{r["player_id"] for r in m})
