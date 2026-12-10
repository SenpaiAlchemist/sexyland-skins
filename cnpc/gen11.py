# -*- coding: utf-8 -*-
from gen import *
import json
L = book("Sobre la Púrpura y el Miedo", "Migi", [
    P(H("SOBRE LA\nPÚRPURA Y\nEL MIEDO", "dark_purple"), I("Fragmento de Protocolo Real.\nArchivo de Migi, Maestro de Ceremonias.")),
    P("Quien gobierna solo con ", C("el látigo", "dark_red"), " termina rodeado de conspiradores; quien gobierna solo con ", C("indulgencia", "dark_red"), " termina devorado por sus propios vasallos."),
    P("Por eso la corte del Emperador ", C("Aldric Valtherion", "gold"), " exige ", C("forma, distancia y ceremonial", "dark_purple", True), "."),
    P("Mientras la púrpura brille sin mancha en los salones y los estandartes regresen enteros de las fronteras, Valdoria recordará que ", C("la Corona no pide permiso para reinar.", "gold", True), "\n\n", I("— Migi")),
], "Sobre la Púrpura y el Miedo", "dark_purple", ["Fragmento de Protocolo Real.", "Archivo de Migi."])
json.dump({"l": L}, open(OUT + "/corona/purpura.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
