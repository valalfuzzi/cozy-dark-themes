[Español](README.es.md) · **English**

![cozy-dark-themes](assets/banner-en.png)

# Cozy dark themes

Three calm dark modes and a light one for your web app, in one CSS file.

## Why

Pure black with bright white text is tiring to read at night. These themes sit a few steps above black and keep the text soft, so a screen you stare at all evening stays easy on the eyes:

- **Grafito** (graphite): a soft gray with no hard lines or shadows, in the spirit of the dark modes of note-taking apps. It's the default.
- **Café** (coffee): espresso brown with cream text.
- **Ciruela** (plum): deep plum with pink.

There's also a **light** theme, and the page can follow the system: light by day, dark at night.

## Use it

1. Copy `themes.css` into your project and link it in `<head>`:
   ```html
   <link rel="stylesheet" href="themes.css">
   ```
2. Use the variables in your CSS: `background: var(--bg); color: var(--text);` (the full list is at the top of `themes.css`).
3. Pick a theme on `<html>`. Leave it empty to follow the system, or set it:
   ```html
   <html data-theme="dark" data-dark="cafe">
   ```
   `data-theme` is `light` or `dark`; `data-dark` is `grafito`, `cafe` or `ciruela`.

Want a theme menu that remembers the choice? Add `theme-switcher.js` in `<head>` and call `CozyThemes.set("ciruela")` (or `"system"`, `"light"`, `"grafito"`, `"cafe"`). Open `demo.html` in your browser to try all of them.

![The same app screen in Light, Grafito, Café and Ciruela](assets/example.png)

## Colors

| Variable | Light | Grafito | Café | Ciruela |
| --- | --- | --- | --- | --- |
| `--bg` | `#F4F1EA` | `#191919` | `#1D1510` | `#1E161E` |
| `--surface` | `#FFFFFF` | `#202020` | `#2A1F18` | `#281D28` |
| `--sidebar` | `#EFEBE2` | `#1D1D1D` | `#231A14` | `#221922` |
| `--text` | `#14110F` | `#E6E6E6` | `#F4EAD5` | `#F6E9F2` |
| `--muted` | `#6B665E` | `#9B9B9B` | `#BBA891` | `#B9A3B7` |
| `--accent` | `#B8634A` | `#E07A6A` | `#E28B66` | `#F08A7A` |
| `--shadow` | `#14110F` | none | `#0D0806` | `#120C12` |

Every theme passes WCAG contrast: body text is at least 4.5:1 on its backgrounds and muted text at least 3:1. Run `python3 tools/contrast.py` to see every ratio (no installs needed).

## What's inside

- `themes.css`: all four themes as CSS variables.
- `theme-switcher.js`: optional, under 50 lines. Sets the attributes and remembers the choice.
- `demo.html`: a small app screen with a theme switcher.
- `tools/contrast.py` and `tests/`: the contrast check. Run the tests with `python3 -m unittest discover -s tests`.

## Questions

Shared as-is: open an issue and I'll look when I can. MIT license.

## More tools like this

I publish free tools like this one in my newsletter, [Val en Nerd Heart](https://valatnerdheart.substack.com) (in Spanish).

## Who made it

Me, [Valeria Alfuzzi](https://www.valeriaalfuzzi.com), a Notion consultant and AI systems architect at [Nerd Heart](https://nerdheart.net). If you want something like this for your business, or have an idea to make it better, email me at [team@nerdheart.net](mailto:team@nerdheart.net) or visit [valeriaalfuzzi.com](https://www.valeriaalfuzzi.com).
