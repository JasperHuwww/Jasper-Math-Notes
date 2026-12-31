"""Run with python -m unittest discover -s L-erdos-p1157/code -p test_verifiers.py."""
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def representatives(latin):
    # Generate tiny four-vertex examples without either SDP solver or a stored certificate.
    vertices = range(4)
    for colors in itertools.combinations_with_replacement(range(3 if latin else 1), 4):
        pairs = [(i, j) for i, j in itertools.combinations(vertices, 2)
                 if not latin or colors[i] != colors[j]]
        perms = [p for p in itertools.permutations(vertices)
                 if tuple(colors[i] for i in p) == colors]
        seen = set()
        for bits in itertools.product((0, 1), repeat=len(pairs)):
            edges = tuple(e for e, bit in zip(pairs, bits) if bit)
            if edges in seen:
                continue
            yield [list(colors), edges] if latin else edges
            for p in perms:
                seen.add(tuple(sorted((min(p[i], p[j]), max(p[i], p[j])) for i, j in edges)))


def certificate(latin):
    # With all multipliers zero the maximum is 1 on K4, or 9 * 4 / 12 on K2,2.
    data = dict(N=4, reps=list(representatives(latin)), Y=[])
    if latin:
        data.update(bound="3", blocks=[], lam=[0] * 120, nu=[0] * 45)
    else:
        data.update(bound="1", Bdesc=[], lam=[], Gdesc=[])
    return data


class VerifierTests(unittest.TestCase):
    def check(self, data, error=None, *, optimized=False):
        script = "verify_latin.py" if "blocks" in data else "verify_gen.py"
        with self.subTest(script=script, error=error, optimized=optimized), tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "example.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            args = [sys.executable] + (["-O"] if optimized else [])
            result = subprocess.run(args + [str(Path(__file__).with_name(script)), str(path)],
                                    capture_output=True, text=True, timeout=30)
            if error is None:
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("CERTIFICATE VERIFIED", result.stdout)
            else:
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertNotIn("CERTIFICATE VERIFIED", result.stdout)
                self.assertIn("invalid certificate:", result.stderr)
                self.assertIn(error, result.stderr)

    def test_bounds(self):
        for latin in (False, True):
            for optimized in (False, True):
                data = certificate(latin)
                self.check(data, optimized=optimized)
                data["bound"] = "0"
                self.check(data, "exceeds bound", optimized=optimized)

    def test_coverage_requires_valid_representatives(self):
        # K4 and the graph with only four self-loops both have orbit size one.
        data = certificate(False)
        data["reps"][-1] = [(i, i) for i in range(4)]
        data["bound"] = "5/6"
        self.check(data, "invalid simple graph edge")
        # Translating every color keeps the orbit sizes but removes every row-column pair.
        data = certificate(True)
        for colors, _ in data["reps"]:
            colors[:] = [c + 3 for c in colors]
        data["bound"] = "0"
        self.check(data, "invalid vertex classes")

    def test_counts_and_signs(self):
        for latin in (False, True):
            data = certificate(latin)
            data["lam"].append(0)
            self.check(data, "multiplier count mismatch", optimized=True)
            if latin:
                data["lam"].pop()
            else:
                data["Gdesc"].append(["link", 0])
            data["lam"][0] = -1
            self.check(data, "negative multiplier", optimized=True)
            data = certificate(latin)
            data["reps"].pop()
            self.check(data, "coverage", optimized=True)

    def test_moment_blocks(self):
        for latin in (False, True):
            data = certificate(latin)
            blocks = data["blocks" if latin else "Bdesc"]
            if latin:
                blocks.append([[0], [1], [2], [[0], []], [[[1, 0]], [[1, 1]]]])
            else:
                blocks.append([[], [0, 1], [2, 3], 0, [0, 1]])
            self.check(data, "block count mismatch")
            data["Y"] = [[[0]]]
            self.check(data, "block dimension mismatch")
            data["Y"] = [[[0, 0, 0], [0, 0, 0]]]
            self.check(data, "symmetric PSD")
            data["Y"] = [[[0, 0], [-4, 0]]]
            self.check(data, "symmetric PSD")  # Zero pivot with a nonzero column below it.
            data["Y"] = [[[0, 0], [0, 0]]]
            self.check(data)
            blocks[0][2] = blocks[0][1]
            self.check(data, "invalid block vertices")


if __name__ == "__main__":
    unittest.main()
