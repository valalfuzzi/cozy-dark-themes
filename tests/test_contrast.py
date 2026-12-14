import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
sys.path.insert(0, os.path.join(ROOT, "tools"))

import contrast  # noqa: E402

with open(os.path.join(ROOT, "themes.css"), encoding="utf-8") as f:
    CSS = f.read()
THEMES, SYSTEM = contrast.parse(CSS)


class ContrastTest(unittest.TestCase):
    def test_all_four_themes_are_found(self):
        self.assertEqual(sorted(THEMES), sorted(contrast.THEMES))

    def test_body_text_is_at_least_4_5(self):
        for name, t in THEMES.items():
            for bg in ("--bg", "--surface", "--sidebar"):
                with self.subTest(theme=name, bg=bg):
                    self.assertGreaterEqual(contrast.ratio(t["--text"], t[bg]), 4.5)

    def test_muted_text_is_at_least_3(self):
        for name, t in THEMES.items():
            for bg in ("--bg", "--surface", "--sidebar"):
                with self.subTest(theme=name, bg=bg):
                    self.assertGreaterEqual(contrast.ratio(t["--muted"], t[bg]), 3.0)

    def test_every_required_pair_passes(self):
        for name, fg, bg, r, minimum, required in contrast.check(THEMES):
            if required:
                with self.subTest(theme=name, pair=(fg, bg)):
                    self.assertGreaterEqual(r, minimum)

    def test_system_copy_matches_explicit_copy(self):
        for name in contrast.THEMES[1:]:
            with self.subTest(theme=name):
                self.assertEqual(SYSTEM[name], THEMES[name])

    def test_dark_themes_define_every_variable(self):
        light_vars = set(THEMES["light"])
        for name in contrast.THEMES[1:]:
            with self.subTest(theme=name):
                _, rest = contrast._split_media(contrast.COMMENT_RE.sub("", CSS))
                own = set(contrast._blocks(rest)[name])
                self.assertEqual(light_vars - {"color-scheme"}, own - {"color-scheme"})


class RatioTest(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(contrast.ratio("#000000", "#FFFFFF"), 21.0, places=2)

    def test_same_color_is_1(self):
        self.assertAlmostEqual(contrast.ratio("#777", "#777777"), 1.0)

    def test_rejects_non_hex(self):
        with self.assertRaises(ValueError):
            contrast.hex_to_rgb("rgba(0,0,0,.5)")


if __name__ == "__main__":
    unittest.main()
