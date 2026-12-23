# Generadores de imágenes del perfil

La portada actual del README sale de `gen_banner.py`. Los otros scripts generan las piezas del diseño anterior (árbol de habilidades, radar y tarjetas), que el README ya no usa.

| Script | Genera | Qué se edita |
| --- | --- | --- |
| `gen_banner.py` | `portada-dark.svg`, `portada-light.svg` y sus versiones `portada-movil-*` | `ROL`, `MEDIDA` y `APPS`: los MB medidos definen el largo de cada barra. Requiere `fonttools` y las fuentes que indica el encabezado del script. |
| `gen_stack.py` | `stack-dark.svg`, `stack-light.svg` | La lista `NODES`: cada tecnología con su rama, posición y si ya está aprendida (`learned`). Los grises son las que faltan. |
| `gen_radar.py` | `radar-dark.svg`, `radar-light.svg` | La lista `AXES`: nombre y valor (de 1 a 5) de cada área. |
| `gen_cards.py` | `cards/<id>-dark.svg`, `cards/<id>-light.svg` | La lista `CARDS`: nombre, descripción, tecnologías, fecha de último push y si es destacado. |

`icons.json` tiene los logos (simple-icons, licencia CC0) que usan el árbol y las tarjetas.

## Uso

```powershell
cd tools
python gen_stack.py
python gen_radar.py
python gen_cards.py
```

Las imágenes quedan en `tools/salida/`. Para cambiar la carpeta de salida: `$env:OUT_DIR = "ruta"`.

## Al publicar un cambio

GitHub guarda las imágenes en caché. Copiá los SVG a una carpeta nueva (por ejemplo `assets/v9/`) y actualizá las rutas en el `README.md`; si no, el cambio puede tardar en verse.
