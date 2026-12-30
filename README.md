# Cantera

Demo web de una desarrolladora inmobiliaria ficticia de Buenos Aires. HTML, CSS y JavaScript puros, sin librerías ni compilación.

**Verla en tu compu:** abrí `docs/index.html` con doble clic.

## Publicarla con GitHub Pages
1. En el repositorio: **Settings > Pages**.
2. En **Source**, elegí **Deploy from a branch**.
3. Elegí la rama `main` y la carpeta `/docs`, y guardá. Si queda en `/ (root)` también funciona: `index.html` lleva a `docs/`.

En unos minutos queda en `https://TU-USUARIO.github.io/NOMBRE-DEL-REPO/`. Con el plan gratuito de GitHub, Pages necesita que el repositorio sea público. Las páginas llevan `noindex` para que no aparezcan en buscadores mientras sea una demo.

## Qué hay
- `docs/`: el sitio, listo para publicar.
  - `index.html`, tres proyectos (`proyecto-*.html`), `notas.html` y tres notas (`nota-*.html`).
  - `assets/css`: `tokens.css` (marca), `base.css`, `components.css`, `sections.css`.
  - `assets/js`: `main.js`, `secuencia.js` (escena principal), `arma.js` (Armá tu casa).
  - `assets/secuencia/d` y `/m`: cuadros de escritorio (96) y de móvil (54).
- `fuentes/`: los programas que generan las páginas y las imágenes. Pages no los publica.

## Cambios frecuentes
- **Número de WhatsApp:** en `fuentes/sitio.py`, variable `WA` (código de país, solo dígitos; ej. 54911...). Después, `python3 fuentes/sitio.py`. Sin número, WhatsApp se abre y pide elegir el contacto.
- **Textos, proyectos y notas:** mismo archivo y mismo comando. Las páginas HTML se regeneran: no las edites a mano.
- **Logo:** está trazado a partir de Jost en `sitio.py` (función `palabra`); el archivo suelto es `docs/assets/img/logo-cantera.svg`.
- **Colores y tipografía:** `docs/assets/css/tokens.css`. Los colores de la escena principal están en `LUZ` (`secuencia.js`) y `ETAPAS` (`sitio.py`).

## Volver a renderizar (Python 3.13 y `pip install bpy pillow numpy`)
1. `fuentes/secuencia.sh carpeta` y `fuentes/fijas.sh carpeta/fijas`
2. `python3 fuentes/optimizar.py carpeta carpeta/fijas`

`secuencia.sh` borra los cuadros de escritorio de esa carpeta antes de empezar.

## Licencias
Tipografía Jost: SIL Open Font License (incluida en `docs/assets/fonts`). Imágenes generadas en Blender para este proyecto. La marca, los proyectos y los datos son ilustrativos.
