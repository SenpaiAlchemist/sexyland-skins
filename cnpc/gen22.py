# -*- coding: utf-8 -*-
# Pierge, musico ambulante: dialogos romanticos para la cita de SirCalus y Ushio (dialogos 10130-10135)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/pierge"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
PI = "§4§lPierge:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
R, CANCION, DEDICA, AMOR, CONSEJO, NOCHE = range(10130, 10136)
ROSA = 16733695

D[R] = dialog(R, "Pierge · Músico",
    acc("Un joven pálido, de chaleco granate, desliza los dedos sobre su teclado sin dejar de tocar. Te sonríe con complicidad, sin alzar la voz") + PI +
    "Shhh... no rompamos el momento. Esta noche el bosque está más bonito que de costumbre, ¿no crees? Debe de ser por la compañía.\n\n"
    "§7¿Qué te puedo ofrecer, viajero?",
    [("🎵 Toca algo para nosotros", CANCION, ROSA),
     ("💌 Quiero dedicar una canción", DEDICA, ROSA),
     ("🌙 ¿Qué sabes tú del amor, músico?", AMOR, MORADO),
     ("🕯 Dame un consejo para esta noche", CONSEJO, ORO),
     ("✨ ¿Por qué tocas en mitad del bosque?", NOCHE, AZUL),
     ("Sigue tocando, Pierge.", -1, GRIS)],
    sound="minecraft:block.note_block.chime")

D[CANCION] = dialog(CANCION, "Pierge: Una canción",
    acc("Cierra los ojos. Las notas salen despacio, una detrás de otra, como hojas que caen sin prisa") + PI +
    "Esta se llama §d«Dos velas en el mismo altar»§r. La compuse una noche de invierno, pensando en dos almas que habían cargado demasiado solas... y que por fin dejaron de hacerlo.\n\n"
    "§7Sentaos. Juntos, a ser posible. Las canciones lentas se escuchan mejor hombro con hombro.",
    [("💌 Quiero dedicar una canción", DEDICA, ROSA), ("Volver", R, GRIS)],
    sound="minecraft:block.note_block.harp")

D[DEDICA] = dialog(DEDICA, "Pierge: Una dedicatoria",
    acc("Te guiña un ojo y baja un poco la voz") + PI +
    "Una dedicatoria, qué bonito. No hace falta que me digas el nombre: lo llevas escrito en la forma en que miras hacia allí.\n\n"
    "Esta va §dpara quien te devolvió la paz§r cuando creías que ya no te quedaba. Para quien te hace volver a casa después de cada batalla.\n\n"
    "§7No le digas que te la he contado yo. Que crea que la escribiste tú.",
    [("🎵 Toca algo para nosotros", CANCION, ROSA), ("Volver", R, GRIS)],
    sound="minecraft:block.amethyst_block.chime")

D[AMOR] = dialog(AMOR, "Pierge: El amor",
    acc("Deja de tocar un instante. El silencio del bosque se vuelve enorme") + PI +
    "Poco, la verdad. Toco canciones de amor para otros desde que tengo memoria. Pero sé una cosa: §dno es el que te salva de la oscuridad§r. Es el que se queda contigo dentro de ella, hasta que amanece.\n\n"
    "§7Y en Eldoria, viajero, amanece tarde. Así que elige bien con quién esperas.",
    [("🕯 Dame un consejo para esta noche", CONSEJO, ORO), ("Volver", R, GRIS)])

D[CONSEJO] = dialog(CONSEJO, "Pierge: Un consejo",
    acc("Sonríe sin dejar de mover los dedos sobre las teclas") + PI +
    "Habla menos de lo que fuiste y más de lo que queréis ser. El pasado ya tuvo su turno; esta noche es del futuro.\n\n"
    "Coged una flor del claro, mirad las estrellas entre las ramas y, cuando la canción termine... §dno os soltéis la mano§r.\n\n"
    "§7Yo seguiré tocando. Haced como si no estuviera.",
    [("🌙 ¿Qué sabes tú del amor?", AMOR, MORADO), ("Volver", R, GRIS)])

D[NOCHE] = dialog(NOCHE, "Pierge: El bosque",
    acc("Señala los árboles oscuros que os rodean") + PI +
    "Porque en la ciudad la música se la lleva el ruido: los mercaderes, los guardias, las campanas de la Catedral. Aquí, en el bosque de ébano, cada nota llega hasta donde tiene que llegar.\n\n"
    "Y porque los que se escapan hasta aquí de noche §dnunca vienen a pelear§r. Vienen a esto.\n\n"
    "§7Me gusta tocar para la gente que vino a esto.",
    [("🎵 Toca algo para nosotros", CANCION, ROSA), ("Volver", R, GRIS)])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump({"dialog": R, "lines": ["§d♪ ~ ♫ ~ ♪", "Qué noche tan bonita para estar en buena compañía...", "§7*toca una melodía suave y lenta*", "Shhh... que no se rompa el momento.", "§d¿Una más? Esta es para los enamorados."]},
          open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", sorted(D))
