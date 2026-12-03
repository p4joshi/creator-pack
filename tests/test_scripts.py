#!/usr/bin/env python3
"""Unit tests for the helper scripts. Run: python3 -m unittest discover tests"""
import contextlib
import importlib
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

hook_check = importlib.import_module("hook_check")
text_check = importlib.import_module("text_check")
humanize = importlib.import_module("humanize")
duration = importlib.import_module("duration")
outliers = importlib.import_module("outliers")


class HookTests(unittest.TestCase):
    def test_strong_beats_weak(self):
        strong = hook_check.score("I lost 2 lakh because I priced my first app wrong")
        weak = hook_check.score("Hey guys welcome back, today we talk about some amazing stuff")
        self.assertGreater(strong["score"], weak["score"])
        self.assertEqual(weak["checks"]["direct"]["points"], 0)

    def test_score_range(self):
        for h in ["a", "Why nobody tells you this about 30 day challenges and the real cost"]:
            s = hook_check.score(h)["score"]
            self.assertTrue(0 <= s <= 100)


class TextTests(unittest.TestCase):
    def setUp(self):
        self.limits = text_check.load_limits()

    def test_caption_link_and_hashtags(self):
        cap = "Great tip\nhttps://example.com\n" + " ".join(f"#t{i}" for i in range(31))
        r = text_check.check("ig-caption", cap, self.limits)
        self.assertFalse(r["ok"])
        self.assertTrue(any("link" in i for i in r["issues"]))
        self.assertTrue(any("hashtags" in i for i in r["issues"]))

    def test_title_too_long(self):
        r = text_check.check("yt-title", "x" * 101, self.limits)
        self.assertFalse(r["ok"])

    def test_chapters(self):
        r = text_check.check("yt-description", "Intro\n0:00 Start\n1:00 Middle\n", self.limits)
        self.assertTrue(any("Chapters" in i for i in r["issues"]))
        r = text_check.check("yt-description", "0:00 Start\n1:00 Middle\n2:00 End\n", self.limits)
        self.assertTrue(r["ok"])


class HumanizeTests(unittest.TestCase):
    def test_cleans_and_flags(self):
        raw = "Let\u2019s dive in\u200b \u2014 it\u2019s a game-changer\u2026"
        clean = humanize.humanize(raw)
        self.assertNotIn("\u200b", clean)
        self.assertNotIn("\u2014", clean)
        self.assertNotIn("\u2019", clean)
        self.assertIn("...", clean)
        flagged = [p for _, p in humanize.flags(clean)]
        self.assertIn("let's dive in", flagged)
        self.assertIn("game-changer", flagged)

    def test_out_file(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = os.path.join(d, "in.txt"), os.path.join(d, "out.txt")
            with open(src, "w", encoding="utf-8") as fh:
                fh.write("hello \u2014 world")
            with contextlib.redirect_stderr(io.StringIO()):
                humanize.main([src, "--out", out])
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), "hello, world")


class DurationTests(unittest.TestCase):
    def test_timing(self):
        rows, total = duration.beats("one two three four five six\n[text: hi]\nseven eight", 2.0)
        self.assertEqual(rows[1]["spoken"], False)
        self.assertAlmostEqual(total, 3.3 + 1.3, places=5)


class OutlierTests(unittest.TestCase):
    def test_rank(self):
        rows = [
            {"account": "a", "title": "t1", "views": "1k"},
            {"account": "a", "title": "t2", "views": "1,000"},
            {"account": "a", "title": "t3", "views": "10k"},
            {"account": "b", "title": "t4", "views": "1m"},
            {"account": "b", "title": "t5", "views": "1m"},
        ]
        ranked, med = outliers.analyse(rows)
        self.assertEqual(ranked[0]["title"], "t3")
        self.assertAlmostEqual(ranked[0]["_multiple"], 10.0)
        self.assertEqual(outliers.to_num("2 lakh"), 200000)


if __name__ == "__main__":
    unittest.main()
