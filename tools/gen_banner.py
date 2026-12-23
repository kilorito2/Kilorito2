"""Genera la portada del perfil (assets/v8/portada-*.svg).

El nombre va en trazos, así se ve igual en cualquier equipo. Las dos barras
están a escala: el largo sale de los MB medidos, no se dibujan a ojo.

Requiere fonttools y las fuentes (licencia OFL) en FONTS_DIR:
  space-grotesk-latin-600-normal.woff  (npm: @fontsource/space-grotesk)
  manrope-latin-500-normal.woff        (npm: @fontsource/manrope)
"""
import os
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

AQUI = Path(__file__).parent
FONTS = Path(os.environ.get("FONTS_DIR", AQUI / "fonts"))
OUT = Path(os.environ.get("OUT_DIR", AQUI / "salida"))

ROL = "Desarrollador de software en Tucumán, Argentina"
MEDIDA = "RAM en segundo plano, sin audio, en la misma PC"
# Fuente: github.com/kilorito2/rust-sonar#benchmark-vs-steelseries-gg
APPS = [("Rust Sonar", "4,8 MB", 4.8), ("SteelSeries GG", "275 MB", 275.0)]

TEMAS = {
    "dark": dict(texto="#f3f2ee", suave="#9a9ca6", acento="#3d7bff", barra="#6b7280"),
    "light": dict(texto="#1f2328", suave="#59636e", acento="#1f5fe0", barra="#8c959f"),
}


class Fuente:
    def __init__(self, archivo):
        self.f = TTFont(FONTS / archivo)
        self.glifos, self.cmap = self.f.getGlyphSet(), self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm

    def ancho(self, texto, px, track=0.0):
        avances = sum(self.glifos[self.cmap[ord(c)]].width for c in texto)
        return avances * px / self.upm + track * px * (len(texto) - 1)

    def trazo(self, texto, x, y, px, color, track=0.0, fin=False):
        if fin:
            x -= self.ancho(texto, px, track)
        pluma, e = SVGPathPen(self.glifos, lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), px / self.upm
        for c in texto:
            g = self.glifos[self.cmap[ord(c)]]
            g.draw(TransformPen(pluma, (e, 0, 0, -e, x, y)))
            x += g.width * e + track * px
        return f'<path fill="{color}" d="{pluma.getCommands()}"/>'


def portada(tema, w, lineas, rol_px, dato_px, nota_px):
    t = TEMAS[tema]
    titulo, cuerpo = Fuente("space-grotesk-latin-600-normal.woff"), Fuente("manrope-latin-500-normal.woff")
    track = -0.035
    # La línea más larga ocupa todo el ancho.
    px = min(100 * w / titulo.ancho(l, 100, track) for l in lineas) * 1.005
    s, y = [], px * 0.80
    for i, l in enumerate(lineas):
        y += px * 0.98 if i else 0
        s.append(titulo.trazo(l, -px * 0.04, y, px, t["texto"], track))
    y += px * 0.24 + rol_px * 1.35
    s.append(cuerpo.trazo(ROL, 0, y, rol_px, t["suave"]))
    y += rol_px * 1.6
    maximo = max(v for *_, v in APPS)
    for i, (nombre, dato, v) in enumerate(APPS):
        y += dato_px * 1.5
        s.append(cuerpo.trazo(nombre, 0, y, dato_px, t["texto"]))
        s.append(cuerpo.trazo(dato, w, y, dato_px, t["texto"], fin=True))
        y += dato_px * 0.55
        color = t["barra"] if i else t["acento"]
        s.append(f'<rect y="{y:.1f}" width="{w * v / maximo:.1f}" height="14" fill="{color}"/>')
        y += 14 + dato_px * 0.2
    y += nota_px * 1.7
    s.append(cuerpo.trazo(MEDIDA, 0, y, nota_px, t["suave"]))
    h = round(y + nota_px * 1.2)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + "".join(s) + "</svg>\n"


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for tema in TEMAS:
        (OUT / f"portada-{tema}.svg").write_text(
            portada(tema, 1200, ["Luciano Rodríguez López"], 30, 26, 21), encoding="utf-8", newline="\n")
        (OUT / f"portada-movil-{tema}.svg").write_text(
            portada(tema, 640, ["Luciano", "Rodríguez López"], 27, 27, 25), encoding="utf-8", newline="\n")
