"""Print WCAG contrast ratios for every theme in themes.css.

Usage:  python3 tools/contrast.py [path/to/themes.css]

Standard library only. Exits with 1 if a required pair is below its minimum
or if a dark theme's two copies (system mode and data-theme="dark") differ.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSS = os.path.join(HERE, os.pardir, "themes.css")

THEMES = ["light", "grafito", "cafe", "ciruela"]

# (foreground, background, minimum ratio)
REQUIRED = [
    ("--text", "--bg", 4.5),
    ("--text", "--surface", 4.5),
    ("--text", "--sidebar", 4.5),
    ("--muted", "--bg", 3.0),
    ("--muted", "--surface", 3.0),
    ("--muted", "--sidebar", 3.0),
    ("--titlebar-text", "--titlebar", 4.5),
] + [("--on-tint", "--tint-" + c, 4.5) for c in ("yellow", "green", "pink", "purple", "blue")]

# Shown for information, not enforced.
EXTRA = [
    ("--accent", "--surface", 3.0),
    ("--muted", "--subtle", 3.0),
]

BLOCK_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")
DECL_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")
COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)


def _decls(body):
    return {k: v.strip() for k, v in DECL_RE.findall(body)}


def _which(selector):
    """Theme name for a selector, or None if it isn't a theme block."""
    s = " ".join(selector.split())
    if s == ":root":
        return "light"
    if 'data-theme="dark"' in s or ':not([data-theme="light"])' in s:
        m = re.search(r'data-dark="(\w+)"', s)
        return m.group(1) if m else "grafito"
    return None


def _split_media(css):
    """Return (inside the @media block, everything else)."""
    start = css.find("@media")
    if start == -1:
        return "", css
    open_at = css.index("{", start)
    depth = 0
    for i in range(open_at, len(css)):
        if css[i] == "{":
            depth += 1
        elif css[i] == "}":
            depth -= 1
            if depth == 0:
                return css[open_at + 1:i], css[:start] + css[i + 1:]
    raise ValueError("unbalanced braces in @media block")


def _blocks(css):
    out = {}
    for selector, body in BLOCK_RE.findall(css):
        name = _which(selector)
        if name:
            out[name] = _decls(body)
    return out


def _layer(blocks, light):
    """Resolve each theme the way the cascade does: light, then grafito, then the flavor."""
    out = {"light": dict(light)}
    for name in THEMES[1:]:
        if name in blocks:
            t = dict(light)
            t.update(blocks.get("grafito", {}))
            t.update(blocks[name])
            out[name] = t
    return out


def parse(css):
    """Return (themes, system_copies) as {name: {var: value}}.

    themes: what you get with data-theme set on <html>.
    system_copies: what you get from prefers-color-scheme with no data-theme.
    """
    media, rest = _split_media(COMMENT_RE.sub("", css))
    explicit = _blocks(rest)
    light = explicit.get("light", {})
    return _layer(explicit, light), _layer(_blocks(media), light)


def hex_to_rgb(value):
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", v):
        raise ValueError("not a solid hex color: %r" % value)
    return tuple(int(v[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(rgb):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    a, b = luminance(hex_to_rgb(fg)), luminance(hex_to_rgb(bg))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def check(themes):
    """Yield (theme, fg, bg, ratio, minimum, required) for every pair."""
    for name in THEMES:
        t = themes[name]
        for fg, bg, minimum in REQUIRED:
            yield name, fg, bg, ratio(t[fg], t[bg]), minimum, True
        for fg, bg, minimum in EXTRA:
            yield name, fg, bg, ratio(t[fg], t[bg]), minimum, False


def main(argv):
    path = argv[1] if len(argv) > 1 else DEFAULT_CSS
    with open(path, encoding="utf-8") as f:
        themes, system = parse(f.read())
    failed = False
    current = None
    for name, fg, bg, r, minimum, required in check(themes):
        if name != current:
            print("\n" + name)
            current = name
        ok = r >= minimum
        mark = "ok  " if ok else ("FAIL" if required else "low ")
        note = "" if required else "  (info)"
        print("  %s %-15s on %-13s %5.2f:1  (min %.1f)%s" % (mark, fg, bg, r, minimum, note))
        failed = failed or (required and not ok)
    for name in THEMES[1:]:
        if system.get(name) != themes.get(name):
            print("\nFAIL %s: the system-mode copy and the data-theme=\"dark\" copy differ" % name)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
