# -*- coding: utf-8 -*-
# Gremio: "Lo Que Susurra en el Barro" (quests 61-62) - Edergart + eco de El Loco. Dialogos 10149-10156.
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/susurro"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Q = {}
ED = "§a§lEdergart:§r "
LO = "§8§lEl Loco:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
L_SALUDO, L_SELLO, L_AVISO, E_INI, E_LORE, E_OBJ, E_FASE2, L_NOTA = range(10149, 10157)
S = "numismatic-overhaul:silver_coin"; G = "numismatic-overhaul:gold_coin"

N_NAME = '{"text":"Papel chamuscado","color":"gray","bold":true,"italic":false}'
N_L1 = '{"text":"Una espada clavada en un aro, dibujada a tiza.","color":"dark_gray","italic":true}'
N_L2 = '{"text":"Debajo hay un 32 escrito.","color":"dark_gray","italic":true}'
NOTA = '{ "display": { "Name": %s, "Lore": [ %s, %s ] }, "sexyland": { "nota_loco": 1b } }' % (js(N_NAME), js(N_L1), js(N_L2))
NOTA_SNBT = "{display:{Name:'%s',Lore:['%s','%s']},sexyland:{nota_loco:1b}}" % (N_NAME, N_L1, N_L2)

INFORME = book("Informe de Incidencia", "Edergart, Secretario del Gremio", [
    P(H("GREMIO DE\nAVENTUREROS\nDE VALDORIA", "dark_aqua"), I("Registro de Edergart.\nInforme de Incidencia — Apunte al Margen.")),
    P("Encargo completado en las inmediaciones del Gremio, en los lindes de la ruta. Amenazas contenidas y muestras recogidas ", C("conforme a lo estipulado en el contrato", "dark_green"), "."),
    P(C("Observación administrativa:\n\n", "dark_aqua", True), "Se detectaron restos atípicos en el perímetro y la presencia errática de un individuo sin filiación conocido como ", C("El Loco", "dark_gray", True), "."),
    P(I("(Añadido a lápiz en el margen inferior, con trazo irregular):\n\n"), C("«La cera arde, la tinta se borra y el acero aguanta... hasta que la cerradura cede.»", "dark_red")),
], "Informe de Incidencia — Apunte al Margen", "dark_aqua", ["Registro oficial de Edergart.", "Alguien ha escrito algo a lápiz en el margen."])

# ---------------- EDERGART ----------------
D[E_INI] = dialog(E_INI, "Edergart: Lo Que Susurra en el Barro",
    acc("Pasa un dedo por el filo de una hoja del registro sin levantar la vista de inmediato, con gesto seco y metódico") + ED +
    "Has cumplido el Juramento sin perder la cabeza ni el equipo, así que tu nombre ya no suena a novato perdido. Pero han llegado noticias de un punto cerca de los caminos donde las cosas no se comportan como deberían.\n\n"
    "Al Gremio no le importan los cuentos de púlpito ni las teorías de torre; §anos importa que el camino siga abierto y que el contrato salga limpio§r.",
    [("¿Qué ocurre exactamente en esa zona?", E_LORE, AZUL),
     ("Dime qué hay que abatir y traer. Lo haré.", E_OBJ, VERDE),
     ("Ahora mismo no me interesa. Vuelvo luego.", -1, GRIS)],
    avq=[(AFTER, 57), (CANSTART, 61)], sound="minecraft:item.book.page_turn")
D[E_LORE] = dialog(E_LORE, "Edergart: El criterio del Gremio",
    acc("Deja la pluma a un lado y te mira con frialdad calculada") + ED +
    "Cuando la Corona aprieta, los señores miran hacia otro lado; cuando la Catedral habla, todo es pecado o milagro; y cuando La Alta Concordia calla, suele haber algún desastre mal tapado. §aNosotros cobramos por despejar el terreno y traer pruebas§r.\n\n"
    "Ah, y si te cruzas con ese desarrapado que llaman §8El Loco§r rondando por ahí, no te creas todo lo que balbucea... §7pero tampoco te fíes de que no haya visto nada.",
    [("Entendido. Vamos con el encargo.", E_OBJ, VERDE),
     ("Lo tendré en cuenta. Hasta luego.", -1, GRIS)])
D[E_OBJ] = dialog(E_OBJ, "Edergart: Objetivos del contrato",
    acc("Marca una línea firme en el cuaderno y te dirige una mirada seria") + ED +
    "Ve a los lindes del Gremio y de la ruta, §fabate a 6 zombis, 4 esqueletos y 2 arañas§r, y tráeme §f6 huesos§r como muestras, junto con §fcualquier objeto o nota extraña§r que encuentres por la zona. Dicen que El Loco ronda por allí: §7habla con él, a veces se le caen cosas de los bolsillos.§r\n\n"
    "Hazlo con cabeza, cobra lo tuyo y deja que las facciones se maten entre ellas mientras nosotros mantenemos el oficio en pie.",
    [("Acepto el contrato. Volveré con las pruebas.", -1, VERDE),
     ("Necesito prepararme antes. Nos vemos.", -1, GRIS)],
    quest=61, avq=[(CANSTART, 61)])
D[E_FASE2] = dialog(E_FASE2, "Edergart: Las pruebas",
    acc("Consulta el registro") + ED + "El perímetro ya está más limpio. Ahora tráeme §f6 huesos§r y §fla nota extraña§r. §7Si no la tienes, pregunta a El Loco: rondaba por allí.",
    [("Volver", -1, GRIS)], avq=[(ACTIVE, 62)])

# ---------------- EL LOCO (apoyo) ----------------
D[L_SALUDO] = dialog(L_SALUDO, "El Loco: Saludo en el margen",
    acc("Gira lentamente hacia ti con una sonrisa ladeada y los ojos fijos en el suelo, como escuchando algo bajo las piedras") + LO +
    "¿También vienes a contar huesos con el del libro seco, o a afilar hierro para señores que no saben lo que pisan? §5La tierra está tosiendo§r, y los de arriba siguen discutiendo de quién es la casa mientras cruje el cerrojo.",
    [("¿De qué cerrojo hablas?", L_SELLO, MORADO),
     ("¿Has visto a alguien o algo merodeando por aquí?", L_AVISO, ORO),
     ("Estás delirando. Me voy.", -1, GRIS)],
    avq=[(AFTER, 57)])
D[L_SELLO] = dialog(L_SELLO, "El Loco: El Sello y las tres casas",
    acc("Baja la voz a un murmullo rasposo, señalando hacia la plaza de la capital") + LO +
    "Debajo de la plaza hay una llave clavada que nadie quiso romper del todo cuando el cielo se partió. Unos rezan encima, otros esconden papeles y otros mandan espadas...\n\n"
    "§7pero el que mira sin parpadear ya sabe que la puerta no está cerrada con llave de herrero.",
    [("Dime qué ronda por esta zona.", L_AVISO, ORO),
     ("Sea lo que sea, no me distrae del trabajo.", -1, GRIS)])
D[L_AVISO] = dialog(L_AVISO, "El Loco: Advertencia de campo",
    acc("Vuelve a mirar hacia las sombras con gesto tenso, de repente más lúcido") + LO +
    "No te confíes con los que andan sueltos por los caminos. Hoy matas bichos de barro; mañana el encargo huele a §ftinta vieja§r, a §fpiedra negra§r o a §5ojos que te siguen desde un rincón§r.\n\n"
    "§7Cobra pronto... y no mires mucho tiempo lo que late debajo.",
    [("📜 Edergart busca algo raro de esta zona.", L_NOTA, VERDE),
     ("Lo tendré en cuenta.", -1, GRIS)])
D[L_NOTA] = dialog(L_NOTA, "El Loco: El papel",
    acc("Rebusca en sus bolsillos, saca un papel chamuscado y te lo pone en la mano sin mirarlo") + LO +
    "Toma. Se lo quité al barro antes de que se lo comiera. Llévaselo al del libro seco. Que lo apunte, que le gusta apuntar.\n\n"
    "§7Y cuando lo mire... que cuente los pasos hasta la puerta.",
    [("Gracias... supongo.", -1, GRIS)], avq=[(ACTIVE, 62)])
# el comando de entrega de la nota (sin acentos en el comando)
D[L_NOTA] = D[L_NOTA].replace('"DialogCommand": ""', '"DialogCommand": %s' % js("give @dp minecraft:paper" + NOTA_SNBT + " 1"), 1)

# ---------------- MISIONES ----------------
Q[61] = quest(61, "Lo Que Susurra en el Barro I: El perímetro", 2,
    "Edergart quiere el perímetro de los lindes del Gremio y de la ruta despejado. Abate 6 zombis, 4 esqueletos y 2 arañas.",
    acc("Los últimos cuerpos caen en el barro. Algo, muy hondo, parece removerse") + "§aPerímetro despejado.§r Ahora reúne §f6 huesos§r y busca §fun objeto o nota extraña§r por la zona. Habla con §8El Loco§r: suele rondar por allí.",
    [item(0, S, 15)], 600, completion=1, nextq=62,
    kills=[("Zombie", 6), ("Skeleton", 4), ("Spider", 2)])
Q[62] = quest(62, "Lo Que Susurra en el Barro II: Las pruebas", 0,
    "Lleva a Edergart, en el Gremio de Aventureros, 6 huesos como muestras de la zona y el papel chamuscado que guarda El Loco.",
    acc("Revisa las muestras y el papel con ceño fruncido, anota el cierre en el libro y desliza la paga") + ED +
    "Bien. El perímetro está más limpio y el registro queda cerrado. Quédate con tu paga y este informe. §7Si de verdad hay algo agitándose bajo el suelo o detrás de las sombras de Valdoria, tarde o temprano nos tocará pisarlo más a fondo.",
    [item(0, G, 1), item(1, S, 30), item(2, "minecraft:golden_apple", 2), item(3, "minecraft:written_book", 1, INFORME)],
    1500, completer="Edergart", nextq=-1,
    items=[item(0, "minecraft:bone", 6), item(1, "minecraft:paper", 1, NOTA)], ignore_nbt=0)

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in Q.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump({"edergart_root": 9330, "edergart_opt": ["📜 ¿Hay algún encargo nuevo?", E_INI], "edergart_opt2": ["📋 Informe: las pruebas", E_FASE2],
           "loco_root": 10140, "loco_opt": ["🪶 ¿Qué haces aquí, en el margen?", L_SALUDO]}, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", sorted(D), sorted(Q))
