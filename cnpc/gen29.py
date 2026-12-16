# -*- coding: utf-8 -*-
# Aventureros del Gremio (V): Van Hohenheim (dialogos 10300-10305)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros5"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []
BASE = 10300

def npc(i, uuid, slug, nombre, sonido, intro, temas, despedida, encargo, lineas):
    b = BASE + i * 6
    R, E = b, b + 4
    ops = [(t[0], b + 1 + k, t[1]) for k, t in enumerate(temas)]
    ops.append(("📜 ¿Tienes algún encargo para mí?", E, VERDE))
    ops.append((despedida, -1, GRIS))
    D[R] = dialog(R, nombre + " · Aventurero", intro, ops, sound=sonido)
    for k, t in enumerate(temas):
        did = b + 1 + k
        otros = [(o[0], b + 1 + j, o[1]) for j, o in enumerate(temas) if j != k]
        D[did] = dialog(did, nombre + ": " + t[2], t[3], otros + [("Volver", R, GRIS)])
    D[E] = dialog(E, nombre + ": Encargos", encargo, [("Volver", R, GRIS)])
    APPLY.append({"uuid": uuid, "slug": slug, "name": nombre, "dialog": R, "lines": lineas})

def P_(color, n): return "§%s§l%s:§r " % (color, n)
def acc(t): return "§7§o(" + t + ")§r\n\n"

# 0 ---------------- VAN HOHENHEIM ----------------
VH = P_("6", "Hohenheim")
npc(0, "e8b1fea2-1c3c-47bf-b07e-5bf98265b92c", "van_hohenheim", "Van Hohenheim", "minecraft:block.amethyst_block.chime",
    acc("Un hombre alto, de barba rubia, gafas pequeñas y coleta, está sentado junto a la ventana del Gremio. Mira a Edward desde lejos, sin acercarse. Cuando te ve, sonríe con cansancio") + VH +
    "Ah. Perdona, no te había visto. Estaba... observando.\n\n§7Me llamo Hohenheim. Soy alquimista, y viajo desde hace más tiempo del que te creerías.",
    [("⚗ ¿Conoces a Edward Elric?", ORO, "Padre",
      acc("Se ajusta las gafas. Le tiemblan un poco las manos") + VH +
      "Es mi hijo. El mayor.\n\n"
      "Me fui de casa cuando él era un niño. Tenía mis razones, y ninguna basta. §cNo estuve cuando su madre murió. No estuve cuando intentaron traerla de vuelta.§r\n\n"
      "§7Él no quiere hablarme. Lo entiendo. Así que me siento aquí, cerca, por si algún día cambia de opinión. Por favor, no le digas que te lo he contado."),
     ("⏳ ¿Cuánto tiempo llevas viajando?", MORADO, "Esclavo número veintitrés",
      acc("Mira sus manos como si fueran de otra persona") + VH +
      "Siglos. Nací esclavo en un reino del desierto que ya no existe: §6Xerxes§r. Un ser encerrado en un frasco me dio un nombre... y su rey me robó todo lo demás.\n\n"
      "En una sola noche, la gente de Xerxes se convirtió en piedra roja. §5Medio millón de almas viven dentro de mí.§r Las conozco a todas por su nombre. Hablo con ellas cuando no puedo dormir.\n\n"
      "§7Por eso no envejezco. Y por eso no me perdono."),
     ("🔴 ¿Qué piensas de la magia de Eldoria?", AZUL, "El flujo de la tierra",
      acc("Apoya la palma en el suelo de piedra, sin dibujar ningún círculo. La piedra se calienta bajo su mano") + VH +
      "Bajo Eldoria corre un flujo, como un río de energía. Los magos de la Torre lo llaman éter. Los sacerdotes del §6Dios Supremo§r, gracia. §7Es lo mismo, con distinto nombre.§r\n\n"
      "Lo que me preocupa es lo que he notado en las mazmorras: alguien está desviando ese flujo, como hicieron una vez en Xerxes. §cSi se repite, no quedará nadie para contarlo.§r\n\n"
      "§7Por eso me he unido al Gremio. Los aventureros bajan a sitios donde los sabios no se atreven.")],
    "Cuida de los tuyos mientras puedas.",
    acc("Se levanta despacio y saca un cuaderno lleno de diagramas") + VH +
    "Estoy cartografiando las corrientes de energía bajo Valdoria. Si en alguna mazmorra ves §cpiedras rojas que laten§r o círculos tallados en el suelo, no los toques. Ven a decírmelo.\n\n"
    "§7Y si ves a Edward metido en un lío... avísame también. Aunque luego él no quiera saber que fui yo.",
    ["§7Edward ha crecido mucho... aunque él diga que no.", "*habla en voz baja con alguien que no está ahí*", "Toda la gente que hay dentro de mí tiene nombre.", "§6El flujo de la tierra se está torciendo."])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(D), min(D), max(D))
