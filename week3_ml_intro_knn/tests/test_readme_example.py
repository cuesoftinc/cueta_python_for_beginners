# tests/test_readme_example.py — keeps the worked example in README.md true
import os, re, unittest
from student.ml_knn import euclid, knn_predict, evaluate

README = os.path.join(os.path.dirname(__file__), "..", "README.md")
TRAIN = [(1.0, 1.0, "A"), (3.0, 2.0, "A"), (2.0, 3.0, "A"),
         (5.0, 3.0, "B"), (6.0, 5.0, "B"), (5.0, 6.0, "B")]
TEST = [(4.0, 3.0, "B"), (5.0, 4.0, "B"), (2.0, 2.0, "A"), (6.0, 4.0, "B")]


def readme_tables():
    """Return every table row of README.md as a list of cell lists."""
    with open(README, "r", encoding="utf-8") as f:
        text = f.read()
    return text, [[c.strip() for c in line.strip().strip("|").split("|")]
                  for line in text.splitlines() if line.startswith("|")]


def ranked(point):
    rows = sorted(((euclid((x, y), point), lab, (x, y)) for x, y, lab in TRAIN), key=lambda t: t[0])
    return [[f"({int(x)}, {int(y)})", lab, f"{d:.3f}"] for d, lab, (x, y) in rows]


class ReadmeExample(unittest.TestCase):
    def test_distance_tables_match_code(self):
        _, rows = readme_tables()
        for point in [(4.0, 3.0), (5.0, 4.0)]:
            for rank, expected in enumerate(ranked(point)[:3], 1):
                self.assertIn([str(rank)] + expected, rows, f"README row {rank} for {point} is out of date")
        for rank, expected in enumerate(ranked((4.0, 3.0)), 1):
            self.assertIn([str(rank)] + expected, rows)

    def test_plot_shows_the_training_points_and_the_new_point(self):
        text, _ = readme_tables()
        plot = {}
        for m in re.finditer(r"^(\d) \| ((?:[.AB?] ?)+)$", text, flags=re.M):
            for x, cell in enumerate(m.group(2).split()):
                if cell != ".":
                    plot[(float(x), float(m.group(1)))] = cell
        expected = {(x, y): lab for x, y, lab in TRAIN}
        expected[(4.0, 3.0)] = "?"
        self.assertEqual(plot, expected)

    def test_votes_and_k(self):
        self.assertEqual(knn_predict(TRAIN, (4.0, 3.0), k=3), "A")
        self.assertEqual(knn_predict(TRAIN, (4.0, 3.0), k=1), "B")
        self.assertEqual(knn_predict(TRAIN, (4.0, 3.0), k=5), "B")
        self.assertEqual(knn_predict(TRAIN, (5.0, 4.0), k=3), "B")
        text, rows = readme_tables()
        self.assertIn(["A", "2"], rows)
        self.assertIn(["B", "1"], rows)
        self.assertIn("with k = 1 the single nearest point is B", text)
        self.assertIn("with k = 5 it is `B` again (3 votes to 2)", text)

    def test_wrong_prediction_in_confusion_matrix(self):
        out = evaluate(TRAIN, TEST, k=3)
        self.assertEqual(out["cm"], {("B", "A"): 1, ("B", "B"): 2, ("A", "A"): 1})
        self.assertAlmostEqual(out["accuracy"], 0.75)
        _, rows = readme_tables()
        for x, y, lab in TEST:
            pred = knn_predict(TRAIN, (x, y), k=3)
            verdict = "yes" if pred == lab else "no"
            self.assertIn([f"({int(x)}, {int(y)})", lab, pred, verdict], rows)
        self.assertIn(["A", "1", "0"], rows)
        self.assertIn(["B", "1", "2"], rows)
        self.assertEqual(knn_predict(TRAIN, (4.0, 3.0), k=1), "B")


if __name__ == "__main__":
    unittest.main()
