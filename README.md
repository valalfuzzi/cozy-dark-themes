[Español](README.es.md) · **English**

![Easy on the Eyes](assets/banner-en.gif)

# Easy on the Eyes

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

## Six looks

Want a different shape, not only a different color? Add `looks.css` after `themes.css`, and `theme-switcher.js` in `<head>`:

- **Glass**: see-through panels floating over soft color.
- **Warm**: cream paper, terracotta and a serif for titles.
- **Calm**: no lines around anything, bigger letters and a quiet sidebar.
- **Islands**: round panels floating on a soft gradient.
- **Sheet**: one page with no boxes. Thin lines and space do the work.
- **Windows**: old desktop windows, with ink borders, hard shadows and pixel titles.

They all work with every theme and with following the system. Call `CozyThemes.setLook("glass")` (or `"warm"`, `"calm"`, `"islands"`, `"sheet"`, `"windows"`; `"classic"` goes back). It remembers the choice.

![Glass and Warm, in light and dark](assets/looks.png)

![Calm, Islands, Sheet and Windows, in light and dark](assets/looks-new.png)

`looks.css` sets the colors, corners, shadows and fonts. The shape of each look (the floating panels, the striped title bars) is a few lines you can copy from `demo.html`. Warm and Windows use free Google fonts if your page loads them, and fonts you already have if not.

| Look | Mode | Background | Card | Text | Accent |
| --- | --- | --- | --- | --- | --- |
| Glass | Light | `#F2F3F8` | `#FFFFFF` | `#1D1D1F` | `#0A6FE8` |
| Glass | Grafito | `#15161C` | `#2A2B32` | `#F5F5F7` | `#4DA3FF` |
| Glass | Café | `#1A120D` | `#30231B` | `#F4EAD5` | `#E2A06B` |
| Glass | Ciruela | `#1A121A` | `#302230` | `#F6E9F2` | `#F2A9BF` |
| Warm | Light | `#FAF7F1` | `#FFFFFF` | `#1F1A16` | `#A9543B` |
| Warm | Grafito | `#1E1A17` | `#2D2723` | `#F6EFE4` | `#E28B66` |
| Warm | Café | `#1D1510` | `#2C2019` | `#F4EAD5` | `#E2A06B` |
| Warm | Ciruela | `#1E161E` | `#2C202C` | `#F6E9F2` | `#F2A9BF` |
| Calm | Light | `#FFFFFF` | `#F4F4F7` | `#1D1D1F` | `#0A6FE8` |
| Calm | Grafito | `#1C1C1F` | `#2A2A2F` | `#F5F5F7` | `#4DA3FF` |
| Calm | Café | `#1D1510` | `#2E2119` | `#F4EAD5` | `#E2A06B` |
| Calm | Ciruela | `#1E161E` | `#2F222F` | `#F6E9F2` | `#F2A9BF` |
| Islands | Light | `#E4DDF4` | `#FFFFFF` | `#1D1D1F` | `#0A6FE8` |
| Islands | Grafito | `#2F3A5E` | `#1F2026` | `#F5F5F7` | `#4DA3FF` |
| Islands | Café | `#4A2F25` | `#271B14` | `#F4EAD5` | `#E2A06B` |
| Islands | Ciruela | `#573558` | `#2C1F2D` | `#F6E9F2` | `#F2A9BF` |
| Sheet | Light | `#FFFFFF` | `#FFFFFF` | `#1D1D1F` | `#0A6FE8` |
| Sheet | Grafito | `#202020` | `#202020` | `#F5F5F7` | `#4DA3FF` |
| Sheet | Café | `#211813` | `#211813` | `#F4EAD5` | `#E2A06B` |
| Sheet | Ciruela | `#241A24` | `#241A24` | `#F6E9F2` | `#F2A9BF` |
| Windows | Light | `#E4DED0` | `#FFFDF9` | `#1D1D1F` | `#A9543B` |
| Windows | Grafito | `#121317` | `#1E1F25` | `#F5F5F7` | `#4DA3FF` |
| Windows | Café | `#150E0A` | `#2C2019` | `#F4EAD5` | `#E2A06B` |
| Windows | Ciruela | `#171017` | `#2C202C` | `#F6E9F2` | `#F2A9BF` |

To keep it fluid, animate only `transform` and `opacity`, and use `--blur` only on things that float. An independent project, not affiliated with Apple.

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
- `looks.css`: optional. The six looks.
- `theme-switcher.js`: a small helper, needed for the looks. Sets the attributes and remembers the choice.
- `demo.html`: a small app screen with a theme switcher.
- `tools/contrast.py` and `tests/`: the contrast check. Run the tests with `python3 -m unittest discover -s tests`.

## Questions

Shared as-is: open an issue and I'll look when I can. MIT license.

## More tools like this

I publish free tools like this one in my newsletter, [Val en Nerd Heart](https://valatnerdheart.substack.com) (in Spanish).

## Who made it

Me, [Valeria Alfuzzi](https://www.valeriaalfuzzi.com), a Notion consultant and AI systems architect at [Nerd Heart](https://nerdheart.net). If you want something like this for your business, or have an idea to make it better, email me at [team@nerdheart.net](mailto:team@nerdheart.net) or visit [valeriaalfuzzi.com](https://www.valeriaalfuzzi.com).
