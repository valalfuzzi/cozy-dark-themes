**Español** · [English](README.md)

![Easy on the Eyes](assets/banner.gif)

# Easy on the Eyes

Tres modos oscuros tranquilos y uno claro para tu app web, en un solo archivo CSS.

## Por qué

El negro puro con letras blanco brillante cansa la vista de noche. Estos temas quedan unos pasos por encima del negro y mantienen el texto suave, así que una pantalla que miras toda la noche se sigue leyendo cómoda:

- **Grafito**: un gris suave, sin líneas duras ni sombras, al estilo de los modos oscuros de las apps de notas. Es el de por defecto.
- **Café**: marrón espresso con texto color crema.
- **Ciruela**: morado oscuro con rosa.

También trae un tema **claro**, y la página puede seguir al sistema: claro de día y oscuro de noche.

## Cómo usarlo

1. Copia `themes.css` a tu proyecto y enlázalo en el `<head>`:
   ```html
   <link rel="stylesheet" href="themes.css">
   ```
2. Usa las variables en tu CSS: `background: var(--bg); color: var(--text);` (la lista completa está al principio de `themes.css`).
3. Elige el tema en `<html>`. Si lo dejas vacío, sigue al sistema; si no, ponlo así:
   ```html
   <html data-theme="dark" data-dark="cafe">
   ```
   `data-theme` es `light` o `dark`; `data-dark` es `grafito`, `cafe` o `ciruela`.

¿Quieres un menú de temas que recuerde lo que eligió cada persona? Agrega `theme-switcher.js` en el `<head>` y llama `CozyThemes.set("ciruela")` (o `"system"`, `"light"`, `"grafito"`, `"cafe"`). Abre `demo.html` en tu navegador para probarlos todos.

![La misma pantalla de una app en Claro, Grafito, Café y Ciruela](assets/example.png)

## Dos looks estilo Mac

¿Quieres algo más suave que los bordes clásicos? Agrega `looks.css` después de `themes.css`, y `theme-switcher.js` en el `<head>`:

- **Glass** (vidrio): paneles transparentes que flotan sobre un color suave.
- **Warm** (cálido): papel crema, terracota y una letra con serifa en los títulos.

Los dos funcionan con todos los temas y siguiendo al sistema. Llama `CozyThemes.setLook("glass")` (o `"warm"`, o `"classic"` para volver). Recuerda la elección.

![Glass y Warm, en claro y oscuro](assets/looks.png)

| Look | Modo | Fondo | Tarjeta | Texto | Acento |
| --- | --- | --- | --- | --- | --- |
| Glass | Claro | `#F2F3F8` | `#FFFFFF` | `#1D1D1F` | `#0A6FE8` |
| Glass | Grafito | `#15161C` | `#2A2B32` | `#F5F5F7` | `#4DA3FF` |
| Glass | Café | `#1A120D` | `#30231B` | `#F4EAD5` | `#E2A06B` |
| Glass | Ciruela | `#1A121A` | `#302230` | `#F6E9F2` | `#F2A9BF` |
| Warm | Claro | `#FAF7F1` | `#FFFFFF` | `#1F1A16` | `#A9543B` |
| Warm | Grafito | `#1E1A17` | `#2D2723` | `#F6EFE4` | `#E28B66` |
| Warm | Café | `#1D1510` | `#2C2019` | `#F4EAD5` | `#E2A06B` |
| Warm | Ciruela | `#1E161E` | `#2C202C` | `#F6E9F2` | `#F2A9BF` |

Para que se sienta fluido, anima solo `transform` y `opacity`, y usa `--blur` solo en lo que flota. Es un proyecto independiente, sin relación con Apple.

## Colores

| Variable | Claro | Grafito | Café | Ciruela |
| --- | --- | --- | --- | --- |
| `--bg` | `#F4F1EA` | `#191919` | `#1D1510` | `#1E161E` |
| `--surface` | `#FFFFFF` | `#202020` | `#2A1F18` | `#281D28` |
| `--sidebar` | `#EFEBE2` | `#1D1D1D` | `#231A14` | `#221922` |
| `--text` | `#14110F` | `#E6E6E6` | `#F4EAD5` | `#F6E9F2` |
| `--muted` | `#6B665E` | `#9B9B9B` | `#BBA891` | `#B9A3B7` |
| `--accent` | `#B8634A` | `#E07A6A` | `#E28B66` | `#F08A7A` |
| `--shadow` | `#14110F` | ninguna | `#0D0806` | `#120C12` |

Todos los temas pasan el contraste de WCAG: el texto normal tiene al menos 4,5:1 sobre sus fondos y el texto secundario al menos 3:1. Corre `python3 tools/contrast.py` para ver cada número (no hay que instalar nada).

## Qué hay adentro

- `themes.css`: los cuatro temas como variables de CSS.
- `looks.css`: opcional. Los looks Glass y Warm.
- `theme-switcher.js`: un ayudante pequeño, necesario para los looks. Pone los atributos y recuerda la elección.
- `demo.html`: una pantalla de app pequeña con selector de tema.
- `tools/contrast.py` y `tests/`: la revisión de contraste. Las pruebas se corren con `python3 -m unittest discover -s tests`.

## Preguntas

Lo comparto tal cual: abre un issue y lo reviso cuando pueda. Licencia MIT.

## Más herramientas así

Publico herramientas gratis como esta en mi newsletter, [Val en Nerd Heart](https://valatnerdheart.substack.com).

## Quién lo hizo

Lo hice yo, [Valeria Alfuzzi](https://www.valeriaalfuzzi.com), consultora de Notion y arquitecta de sistemas con IA en [Nerd Heart](https://nerdheart.net). Si quieres algo así para tu negocio, o tienes una idea para mejorarlo, escríbeme a [team@nerdheart.net](mailto:team@nerdheart.net) o pasa por [valeriaalfuzzi.com](https://www.valeriaalfuzzi.com).
