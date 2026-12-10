# -*- coding: utf-8 -*-
from gen import *
import json, os
O = OUT + "/parte3"
PLAC = "§e§lPlácido:§r "
d = dialog(9846, "Plácido: El precio de la calma",
    "§7§o(Plácido cierra la puerta de su despacho antes de hablar y baja la voz hasta casi un susurro)§r\n\n" + PLAC +
    "Los centinelas de la plaza están más tensos que de costumbre y en la corte ya se comenta que algo vibra bajo el pavimento. El Emperador Aldric exige calma absoluta: si la gente cree que el suelo cede o que la Catedral toma la delantera en las calles, gobernar se volverá el doble de caro.\n\n"
    "§7§o(Duda un instante. Luego saca del cajón un papel doblado en cuatro y lo deja sobre la mesa, sin soltarlo del todo)§r\n\n" + PLAC +
    "Esto apareció anoche dentro de mi tintero. Mi tintero, querido amigo. Léelo... y luego olvida que lo has leído.\n\n"
    "§5§o«Mildr reza para aplastar la sombra. Thorne calcula para encerrarla. Aldric ordena sonreír para que nadie huya. Y ninguno de los tres ha mirado todavía qué hay detrás de la cerradura.»§r\n\n§8§o— Un ojo sin párpado dibujado al pie.",
    [("« Otra pregunta", 9610, GRIS), ("Lo he olvidado ya, Plácido.", -1, GRIS)], sound="minecraft:item.book.page_turn", avq=[(AFTER, 37)])
open(O + "/dialogs/9846.json", "w", encoding="utf-8").write(d)
p = json.load(open(O + "/patch.json", encoding="utf-8"))
p["9610"] = options([("✦ La discreción tiene un precio, Plácido...", 9611, ORO),
    ("¿Cómo están realmente las cosas en la corte?", 9613, BLANCO),
    ("✦ Plácido, una palabra discreta...", 9616, ORO),
    ("¿Qué se dice en palacio de los temblores?", 9845, MORADO),
    ("✦ ¿Qué opina el Emperador de todo esto?", 9846, ROJO),
    ("No me meto en intrigas de nobles. Con permiso.", -1, GRIS)])
json.dump(p, open(O + "/patch.json", "w", encoding="utf-8"), ensure_ascii=False)
NOTA2 = book("Nota sin firma II", "???", [
    P(I("(Papel doblado en cuatro, con olor a tinta de cancillería. Al pie, un ojo sin párpado.)\n\n"),
      C("Mildr reza para aplastar la sombra.\n\nThorne calcula para encerrarla.\n\nAldric ordena sonreír para que nadie huya.", "dark_purple")),
    P(C("Y ninguno de los tres ha mirado todavía qué hay detrás de la cerradura.\n\n", "dark_red", True), C("          👁", "dark_purple"))],
    "Nota sin firma", "dark_purple", ["Encontrada en el tintero de Plácido.", "Firmada con un ojo sin párpado."])
json.dump({"nota2": NOTA2}, open(O + "/nota2.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
