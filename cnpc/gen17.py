# -*- coding: utf-8 -*-
# Aventureros del Gremio: Momon, Link, Fiona y Kirito (dialogos 10001-10016)
from gen import *
from cnpcfmt import fmt
import os
O = OUT + "/aventureros"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
MO = "§8§lMomon:§r "; LI = "§a§lLink:§r "; FI = "§d§lFiona:§r "; KI = "§9§lKirito:§r "

# ---------------- MOMON: el veterano de armadura negra, cazador de colosos ----------------
D[10001] = dialog(10001, "Momon · Aventurero",
    "§7§o(Una armadura negra, abollada en mil sitios, se gira despacio. Detrás del yelmo, una voz grave y tranquila)§r\n\n" + MO +
    "Otro que viene a preguntar por monstruos. Bien. Al menos tienes el sentido común de preguntar antes de morir.\n\n"
    "§7¿Qué quieres saber?",
    [("⚔ Háblame de los colosos que has cazado", 10002, ORO),
     ("¿Cómo se prepara uno para un gigante?", 10003, BLANCO),
     ("¿Por qué sigues en esto?", 10004, MORADO),
     ("Que la armadura te aguante, Momon.", -1, GRIS)],
    sound="minecraft:item.armor.equip_netherite")
D[10002] = dialog(10002, "Momon: Los colosos",
    "§7§o(Golpea el peto con los nudillos. Suena hueco, como una campana rota)§r\n\n" + MO +
    "He visto a §6Ignis§r arder en su fortaleza del Nether, con una espada más grande que esta puerta. He visto a la §4Monstruosidad de Netherita§r levantarse de la lava como un horno con patas. Y al §3Leviatán§r, en las ruinas hundidas, tragándose barcos enteros.\n\n"
    "Ninguno de ellos te odia, ¿sabes? Simplemente guardan lo que es suyo. §7El error es pensar que por ser grandes son tontos. Aprenden. Cada golpe que fallas, lo recuerdan.",
    [("¿Cómo se prepara uno para un gigante?", 10003, BLANCO), ("Volver", 10001, GRIS)])
D[10003] = dialog(10003, "Momon: Prepararse",
    "§7§o(Cuenta con los dedos enguantados)§r\n\n" + MO +
    "Uno: §fnunca vayas solo§r. El valor no resucita a nadie.\n"
    "Dos: §flleva el doble de comida y el triple de pociones§r de lo que crees que necesitas.\n"
    "Tres: §festudia el terreno antes que al monstruo§r. Las columnas, la lava, el agua... todo es un arma, para ti o para él.\n"
    "Cuatro: §fconoce tu salida§r antes de entrar.\n\n"
    "§7Y cinco: si oyes que la música cambia... corre primero y piensa después.",
    [("⚔ Háblame de los colosos", 10002, ORO), ("Volver", 10001, GRIS)])
D[10004] = dialog(10004, "Momon: Por qué",
    "§7§o(Se queda callado un buen rato)§r\n\n" + MO +
    "Porque alguien tiene que hacerlo. Las aldeas no duermen tranquilas porque los señores firmen tratados. Duermen tranquilas porque alguien como yo se mete en la guarida antes de que la guarida salga a por ellas.\n\n"
    "§7No me interesan los títulos ni las canciones. Me interesa que mañana haya un mañana.",
    [("Volver", 10001, GRIS)])

# ---------------- LINK: el explorador silencioso de ruinas y cielos ----------------
D[10005] = dialog(10005, "Link · Aventurero",
    "§7§o(El joven de túnica verde no dice nada. Solo te mira, sonríe un poco y señala con la cabeza el mapa que lleva enrollado al cinto)§r\n\n" + LI +
    "...\n\n§7§o(Al final, habla. Poco, pero habla)§r\n\n" + LI + "¿Explorar? Yo también.",
    [("🗺 ¿Qué ruinas has explorado?", 10006, VERDE),
     ("☁ ¿Es verdad que hay islas en el cielo?", 10007, AZUL),
     ("¿Qué son las Guaridas Renacientes?", 10008, ORO),
     ("Buen viaje, Link.", -1, GRIS)],
    sound="minecraft:entity.experience_orb.pickup")
D[10006] = dialog(10006, "Link: Ruinas",
    "§7§o(Despliega el mapa. Está lleno de cruces, flechas y dibujos pequeños de llaves)§r\n\n" + LI +
    "Templos en la jungla. Mazmorras bajo los pueblos. Torres de los saqueadores.\n\n"
    "Lo importante no es la espada. §aEs mirar§r. Las paredes con grietas. Las palancas escondidas. Los cofres que no deberían estar donde están.\n\n"
    "§7Y no tocar nada brillante sin comprobar el suelo primero.",
    [("☁ ¿Islas en el cielo?", 10007, AZUL), ("Volver", 10005, GRIS)])
D[10007] = dialog(10007, "Link: El cielo",
    "§7§o(Señala hacia arriba, con los ojos brillantes)§r\n\n" + LI +
    "Sí. §bEl Aether§r. Islas que flotan sobre las nubes, con criaturas que no has visto nunca. Hay guardianes allí arriba... muy antiguos. Y muy enfadados con quien entra sin permiso.\n\n"
    "Se llega con un portal de §ebrillopiedra§r y un cubo de agua.\n\n§7Lleva algo para caer despacio. El suelo de abajo está muy, muy lejos.",
    [("🗺 ¿Y las ruinas?", 10006, VERDE), ("Volver", 10005, GRIS)])
D[10008] = dialog(10008, "Link: Guaridas Renacientes",
    "§7§o(Asiente rápido. Este tema le gusta)§r\n\n" + LI +
    "Cada lunes al amanecer, §6las guaridas vuelven§r. Cofres llenos otra vez. Monstruos nuevos en los generadores.\n\n"
    "Nadie sabe por qué. Los sacerdotes dicen que es castigo. Los de la Torre dicen que es el éter.\n\n§7Yo digo que es una oportunidad.",
    [("Volver", 10005, GRIS)])

# ---------------- FIONA: cazadora de bestias y exorcista ----------------
D[10009] = dialog(10009, "Fiona · Aventurera",
    "§7§o(Una mujer de mirada afilada afila una daga curva. Lleva colgados frascos de colores y un rosario de colmillos)§r\n\n" + FI +
    "Si vienes a contratarme, cobro por cabeza. Si vienes a aprender, cobro por pregunta. Hoy estoy de buen humor: la primera es gratis.",
    [("🐺 ¿Qué son los Campeones?", 10010, ROJO),
     ("☠ ¿Cómo se enfrenta a los muertos de la noche?", 10011, MORADO),
     ("⚗ ¿Qué llevas en esos frascos?", 10012, VERDE),
     ("Me lo pensaré, Fiona.", -1, GRIS)],
    sound="minecraft:item.trident.return")
D[10010] = dialog(10010, "Fiona: Campeones",
    "§7§o(Deja de afilar. Su voz baja un tono)§r\n\n" + FI +
    "Los §cCampeones§r son bestias que han sobrevivido demasiado. Matan, comen, crecen... y algo dentro de ellas se retuerce. Las verás con un aura y un nombre sobre la cabeza.\n\n"
    "Algunos curan a los suyos. Otros explotan al morir. Otros te arrastran hacia ellos o te envenenan la sangre.\n\n"
    "§7Regla de oro: lee su título antes de atacar. El título te dice cómo va a matarte.",
    [("☠ ¿Y los muertos de la noche?", 10011, MORADO), ("Volver", 10009, GRIS)])
D[10011] = dialog(10011, "Fiona: Los muertos de la noche",
    "§7§o(Toca el rosario de colmillos, uno por uno)§r\n\n" + FI +
    "Zombis, esqueletos, arañas... eso es lo de siempre. Lo peligroso es lo que §5no se va al amanecer§r.\n\n"
    "Agua bendita del Sumo Sacerdote para los no muertos. Fuego para las arañas. Y para los fantasmas que vuelan de noche, §fdormir§r: si no duermes, vienen.\n\n"
    "§7Mi oficio es exorcizar señores oscuros. Créeme: los monstruos que hablan son peores que los que gruñen.",
    [("⚗ ¿Qué llevas en esos frascos?", 10012, VERDE), ("Volver", 10009, GRIS)])
D[10012] = dialog(10012, "Fiona: Los frascos",
    "§7§o(Te enseña tres frascos, uno a uno)§r\n\n" + FI +
    "§cRojo§r: curación. El que más se acaba.\n"
    "§6Naranja§r: resistencia al fuego. Sin esto, el Nether te cocina en un suspiro.\n"
    "§8Gris§r: invisibilidad. Para cuando la mejor pelea es la que no ocurre.\n\n"
    "§7Aprende a hacerlas tú. Un aventurero que depende del mercader es un aventurero que acaba muerto en un mal día de mercado.",
    [("Volver", 10009, GRIS)])

# ---------------- KIRITO: espadachin de dos hojas, mazmorras y dimensiones ----------------
D[10013] = dialog(10013, "Kirito · Aventurero",
    "§7§o(Un joven vestido de negro, con dos espadas cruzadas a la espalda, se aparta de la pared y te mide con la mirada)§r\n\n" + KI +
    "¿Buscas compañero para una mazmorra? Depende. ¿Sabes esquivar o solo sabes golpear?",
    [("⚔ ¿Por qué dos espadas?", 10014, AZUL),
     ("🗝 ¿Qué mazmorras merecen la pena?", 10015, ORO),
     ("✦ ¿Has estado en el Nexo Elemental?", 10016, MORADO),
     ("Otro día, Kirito.", -1, GRIS)],
    sound="minecraft:item.armor.equip_chain")
D[10014] = dialog(10014, "Kirito: Dos espadas",
    "§7§o(Desenvaina a medias una de las hojas. Brilla con un azul frío)§r\n\n" + KI +
    "Porque una sola no basta cuando estás rodeado. Pero no te equivoques: §9la segunda espada no es para atacar más§r. Es para no dejar de defenderte mientras atacas.\n\n"
    "§7El que entra a una mazmorra pensando solo en el daño, sale en una caja. Si sale.",
    [("🗝 ¿Qué mazmorras merecen la pena?", 10015, ORO), ("Volver", 10013, GRIS)])
D[10015] = dialog(10015, "Kirito: Mazmorras",
    "§7§o(Cuenta con los dedos, sin dudar)§r\n\n" + KI +
    "La §6Prisión§r y el §6Paseo§r: celdas que cambian cada vez que entras, enemigos rápidos, recompensas buenas. Si mueres allí dentro, empiezas de cero.\n\n"
    "Las guaridas de los colosos, si vas en grupo. Y las §aGuaridas Renacientes§r de los lunes, para practicar.\n\n"
    "§7Consejo: nunca bajes con la armadura rota. El herrero es más barato que el cura.",
    [("✦ ¿Y el Nexo Elemental?", 10016, MORADO), ("Volver", 10013, GRIS)])
D[10016] = dialog(10016, "Kirito: El Nexo Elemental",
    "§7§o(Se pone serio de golpe)§r\n\n" + KI +
    "Sí. Una vez. Es otro mundo, hecho de fuego, agua, tierra y aire que no se mezclan... hasta que lo hacen. Y cuando se mezclan, §5algo despierta§r.\n\n"
    "Los de la Torre lo llaman \"anomalía\". Yo lo llamo el sitio donde casi pierdo las dos espadas.\n\n"
    "§7Si vas, que sea con gente en la que confíes. Allí dentro, la confianza vale más que el diamante.",
    [("Volver", 10013, GRIS)])

for k, v in D.items():
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
print("ok", sorted(D))
