import os
import re
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
sys.path.insert(0, os.path.join(ROOT, "tools"))

import contrast  # noqa: E402

with open(os.path.join(ROOT, "looks.css"), encoding="utf-8") as f:
    CSS = f.read()
BLOCKS = {(m[0], m[1]): contrast._decls(m[2])
          for m in re.findall(r'data-look="(\w+)"\]\[data-mode="(\w+)"\] \{(.*?)\n\}', CSS, re.S)}

LOOKS = ("glass", "warm", "calm", "islands", "sheet", "windows")


def over(rgba, back):
    """A translucent color painted on a solid one, as hex."""
    r, g, b, a = (float(x) for x in re.findall(r"[\d.]+", rgba))
    base = contrast.hex_to_rgb(back)
    return "#" + "".join("%02X" % round(c * a + d * 255 * (1 - a)) for c, d in zip((r, g, b), base))


class LooksTest(unittest.TestCase):
    def test_every_look_in_four_modes(self):
        self.assertEqual(set(BLOCKS), {(k, m) for k in LOOKS for m in contrast.THEMES})

    def test_switcher_and_demo_offer_every_look(self):
        for name in ("theme-switcher.js", "demo.html"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for look in LOOKS:
                with self.subTest(file=name, look=look):
                    self.assertIn('"%s"' % look, text)

    def test_text_is_readable(self):
        for key, t in BLOCKS.items():
            for bg in ("--bg", "--surface", "--sidebar"):
                with self.subTest(theme=key, bg=bg):
                    self.assertGreaterEqual(contrast.ratio(t["--text"], t[bg]), 4.5)
                    self.assertGreaterEqual(contrast.ratio(t["--muted"], t[bg]), 3.0)
            with self.subTest(theme=key, pair="button"):
                self.assertGreaterEqual(contrast.ratio(t["--on-accent"], t["--accent"]), 4.5)

    def test_text_is_readable_over_every_color_of_a_gradient(self):
        for (look, mode), t in BLOCKS.items():
            if "--canvas" not in t:
                continue
            for color in re.findall(r"#[0-9A-F]{6}", t["--canvas"]):
                for back in (color, over(t["--panel"], color) if "--panel" in t else t["--surface"]):
                    with self.subTest(mode=mode, back=back):
                        self.assertGreaterEqual(contrast.ratio(t["--text"], back), 4.5)
                        self.assertGreaterEqual(contrast.ratio(t["--muted"], back), 3.0)


if __name__ == "__main__":
    unittest.main()
