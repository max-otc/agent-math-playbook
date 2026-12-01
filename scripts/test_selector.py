"""Selector behaviour tests. Run: python3 -m unittest discover -s scripts."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import selector  # noqa: E402

FAKE = ("Is it true that for every 2-colouring of the edges of the complete graph on the natural numbers "
        "there is an infinite monochromatic path whose vertices contain arbitrarily long arithmetic progressions?")


class SelectorTest(unittest.TestCase):
    def test_ranks_at_least_five_roots_for_a_combinatorics_problem(self):
        out = selector.select(FAKE, top=6)
        assert len(out) >= 5
        assert [d["rank"] for d in out] == list(range(1, len(out) + 1))
        assert all(out[i]["score"] >= out[i + 1]["score"] for i in range(len(out) - 1))
        assert {"colouring", "graph", "exist-infinite"} <= set(selector.classify(FAKE))
        excluded = selector.select(FAKE, exclude=[out[0]["id"]], top=6)
        assert out[0]["id"] not in {d["id"] for d in excluded}


    def test_reframer_root_is_appended_and_its_outcome_moves_its_prior(self):
        tmpdir = Path(tempfile.mkdtemp())
        tmp = tmpdir / "roots.tsv"
        shutil.copy(selector.TSV, tmp)
        old, selector.TSV = selector.TSV, tmp
        try:
            n = len(selector.load())
            assert selector.main(["add", "--id", "NEW-TEST", "--name", "test root", "--shape-tags", "graph",
                                  "--applies-when", "x", "--first-split", "a | b", "--outcome", "#0:seed"]) == 0
            rows = selector.load()
            assert len(rows) == n + 1 and rows[-1]["origin"].startswith("reframer")
            before = selector.effective_prior(rows[-1], ["graph"])
            assert selector.main(["outcome", "--id", "NEW-TEST", "--problem", "#0", "--result", "win"]) == 0
            after = selector.effective_prior(selector.load()[-1], ["graph"])
            assert after > before
        finally:
            selector.TSV = old
            shutil.rmtree(tmpdir)


if __name__ == "__main__":
    unittest.main()
