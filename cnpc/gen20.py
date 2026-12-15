# -*- coding: utf-8 -*-
# Senku Ishigami: guardian de la sala secreta del portal a Valoria (dialogos 10110-10124, quests 58-60)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/senku"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Q = {}
SE = "§a§lSenku:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
NPC = "Senku Ishigami"
R, QUIEN, LUGAR, VAL, VAL1, VAL2, VAL3, HUB, E0, S58, S59, S60, FIN = range(10110, 10123)

# ---------------- MENU PRINCIPAL ----------------
D[R] = dialog(R, "Senku Ishigami · Aventurero",
    acc("Un joven de pelo verde y puntas imposibles anota fórmulas en una pizarra negra, rodeado de frascos burbujeantes. Ni se gira") + SE +
    "Vaya, vaya. Alguien ha encontrado la puerta. O el Gran Maestre te ha mandado, o tienes más cerebro que el noventa y nueve por ciento de este Gremio.\n\n"
    "§7Sea como sea... esto se pone emocionante.",
    [("🔬 ¿Qué es este lugar?", LUGAR, AZUL),
     ("🌀 Háblame de Valoria", VAL, MORADO),
     ("📜 Expedición a Valoria", HUB, VERDE),
     ("⚗ ¿Quién eres tú?", QUIEN, ORO),
     ("No toco nada. Lo prometo.", -1, GRIS)],
    sound="minecraft:block.brewing_stand.brew")

D[QUIEN] = dialog(QUIEN, "Senku: Quién es",
    acc("Por fin se da la vuelta. Sonríe con media boca, como quien está a punto de resolver un problema") + SE +
    "Senku Ishigami. Aventurero del Gremio, sobre el papel. En la práctica, §ael único que aquí dentro trabaja con ciencia§r.\n\n"
    "Los de la Torre lo llaman magia. Los sacerdotes, milagros. Yo lo llamo §fcosas que todavía nadie se ha molestado en medir§r. Todo tiene una causa. Y si tiene causa, se puede entender, repetir y mejorar.\n\n"
    "§7No me malinterpretes: respeto al Dios Supremo y a los magos. Solo que yo prefiero apuntarlo todo en la pizarra.",
    [("🔬 ¿Qué es este lugar?", LUGAR, AZUL), ("🌀 Háblame de Valoria", VAL, MORADO), ("Volver", R, GRIS)])

D[LUGAR] = dialog(LUGAR, "Senku: La sala secreta",
    acc("Señala con la tiza el marco de piedra oscura que ocupa el fondo de la sala. Doce bloques. Un vacío en el centro que parece respirar") + SE +
    "Esto no existe. Oficialmente. Fuera de esta sala, solo §6el Gran Maestre§r sabe que está aquí... y ahora tú.\n\n"
    "Ese marco es §5un portal a Valoria§r. Lo encontramos medio enterrado bajo los cimientos del Gremio y el Gran Maestre decidió que lo más seguro era no contárselo a nadie y ponerme a mí a vigilarlo. Un científico no presume. Un científico §fobserva§r.\n\n"
    "§7Si sales de aquí, no le cuentes a nadie dónde está la puerta. Ni siquiera a Edergart. Sobre todo a Edergart: lo apuntaría en el registro.",
    [("🌀 ¿Qué hay al otro lado?", VAL, MORADO), ("📜 Expedición a Valoria", HUB, VERDE), ("Volver", R, GRIS)])

# ---------------- LORE DE VALORIA ----------------
D[VAL] = dialog(VAL, "Senku: Valoria",
    acc("Borra media pizarra de un manotazo y dibuja un círculo partido en pedazos") + SE +
    "§5Valoria§r. Un mundo roto. Hace mucho, algo que ellos llaman §fel Colapso Elemental§r reventó la realidad de aquel lado: fuego, agua, tierra y vacío dejaron de obedecer sus propias reglas.\n\n"
    "Lo que quedó es tierra de ruinas, criaturas que no deberían existir y una corrupción que se te mete en el cuerpo si te quedas demasiado.\n\n"
    "§7¿Qué quieres saber?",
    [("☠ ¿Qué es la corrupción?", VAL1, ROJO),
     ("👹 ¿Qué criaturas hay?", VAL2, ORO),
     ("🏛 ¿Qué esconde Valoria?", VAL3, AZUL),
     ("Volver", R, GRIS)])

D[VAL1] = dialog(VAL1, "Senku: La Nihilidad",
    acc("Levanta un frasco con un polvo violeta que se mueve solo dentro del cristal") + SE +
    "Lo llaman §5Nihilidad§r. Cuanto más tiempo pasas allí, más te va calando. No es una maldición: es una §freacción§r. Y si es una reacción, tiene antídoto.\n\n"
    "Viales, frascos y elixires de limpieza: §aCleansing Vial, Flask y Elixir§r. Llévalos siempre. Cuantos más, mejor.\n\n"
    "Otro dato curioso: §cla comida de este mundo se pudre al cruzar§r. Diez mil millones por ciento comprobado. Lleva comida de allí o aprende a cazar en cuanto llegues.",
    [("👹 ¿Qué criaturas hay?", VAL2, ORO), ("🏛 ¿Qué esconde Valoria?", VAL3, AZUL), ("Volver", VAL, GRIS)])

D[VAL2] = dialog(VAL2, "Senku: Las criaturas",
    acc("Despliega un cuaderno lleno de dibujos con flechas, medidas y puntos débiles marcados en rojo") + SE +
    "§fGoblins§r y §fcarroñeros§r: rápidos, cobardes, en grupo. §fDraugr§r: muertos con armadura y escudo, ataca por los lados. §fArañas de madera sombría§r: suben por donde tú no puedes.\n\n"
    "Más adentro: §6trolls§r, que pegan como un ariete, §6vagabundos del pantano§r y escorpiones que mejor ni te cuento.\n\n"
    "Y luego están los grandes. §5El Nigromante§r, en su cripta, que levanta a los muertos como quien pasa páginas. §7De ese prefiero no fiarme de ninguna teoría: hace falta un experimento.",
    [("☠ ¿Qué es la corrupción?", VAL1, ROJO), ("🏛 ¿Qué esconde Valoria?", VAL3, AZUL), ("Volver", VAL, GRIS)])

D[VAL3] = dialog(VAL3, "Senku: Lo que esconde",
    acc("Golpea la pizarra con la tiza, entusiasmado") + SE +
    "§bMinerales que aquí no existen§r: cobalto, ámbar, zafiro, rubí... y metales negros que conducen la energía mejor que cualquier cosa que haya visto la Torre.\n\n"
    "Ruinas con cofres que nadie ha abierto en siglos. Criptas. Fortalezas. Y libros: los habitantes de Valoria dejaron §fpáginas§r de su historia por todas partes. Quien las reúna entenderá qué pasó de verdad en el Colapso.\n\n"
    "§7Con esos materiales, el Gremio podría fabricar cosas que harían palidecer a la Corona. Por eso el Gran Maestre quiere mantenerlo en secreto.",
    [("☠ ¿Qué es la corrupción?", VAL1, ROJO), ("👹 ¿Qué criaturas hay?", VAL2, ORO), ("Volver", VAL, GRIS)])

# ---------------- MISION ----------------
D[HUB] = dialog(HUB, "Senku: Expedición a Valoria",
    acc("Se cruza de brazos y te mide, como quien calcula la resistencia de un material") + SE +
    "Necesito datos de campo. Y los datos no se recogen solos.",
    [("🧪 Acepto la expedición.", E0, VERDE),
     ("📋 Informe: reconocimiento de campo", S58, AZUL),
     ("📋 Informe: muestreo profundo", S59, AZUL),
     ("📋 Informe: el experimento final", S60, ROJO),
     ("🏆 La expedición terminó", FIN, ORO),
     ("Volver", R, GRIS)])

D[E0] = dialog(E0, "Senku: El Método Científico",
    acc("Te tiende un cuaderno en blanco y un trozo de carbón") + SE +
    "Bien. Esto es ciencia, así que vamos por fases:\n\n"
    "§f1. Reconocimiento:§r cruza el portal y abate a las criaturas de la entrada para que pueda estudiar sus restos.\n"
    "§f2. Muestreo profundo:§r adéntrate más y elimina a los que vigilan el interior.\n"
    "§f3. El experimento final:§r acaba con §5el Nigromante§r de Valoria.\n\n"
    "Vuelve a contármelo tras cada fase. §aEl que complete las tres tendrá una recompensa que ni la Torre puede fabricar§r.\n\n"
    "§7Y lleva viales de limpieza. No quiero tener que apuntar tu nombre en la lista de «experimentos fallidos».",
    [("Me pongo en marcha.", -1, VERDE)], quest=58, avq=[(CANSTART, 58)], sound="minecraft:item.book.page_turn")

D[S58] = dialog(S58, "Senku: Reconocimiento",
    acc("Consulta su cuaderno") + SE + "Fase uno: §f8 goblins, 6 draugr y 4 arañas de madera sombría§r, en Valoria. Cuando acabes, vuelve y te doy la siguiente.",
    [("Volver", HUB, GRIS)], avq=[(ACTIVE, 58)])
D[S59] = dialog(S59, "Senku: Muestreo",
    acc("Consulta su cuaderno") + SE + "Fase dos: §f3 trolls, 4 vagabundos del pantano y 5 carroñeros§r. Más adentro, más grandes, más interesantes.",
    [("Volver", HUB, GRIS)], avq=[(ACTIVE, 59)])
D[S60] = dialog(S60, "Senku: El experimento",
    acc("Se le borra la sonrisa por un momento") + SE + "Fase tres: §5el Nigromante§r. Encuentra su cripta y acaba con él. Luego vuelve aquí y te entrego lo prometido. §7No vayas solo.",
    [("Volver", HUB, GRIS)], avq=[(ACTIVE, 60)])
D[FIN] = dialog(FIN, "Senku: Expedición completada",
    acc("Señala tu nombre, escrito con tiza en lo alto de la pizarra, dentro de un círculo") + SE +
    "Expedición a Valoria: §acompletada§r. Tu nombre se queda en la pizarra. En la de los aciertos, para que conste.\n\n"
    "§7Si encuentras algo raro allí abajo, tráemelo. Lo raro es lo único que de verdad merece la pena estudiar.",
    [("Volver", HUB, GRIS)], avq=[(AFTER, 60)])

S = "numismatic-overhaul:silver_coin"; G = "numismatic-overhaul:gold_coin"
Q[58] = quest(58, "Expedición a Valoria I: Reconocimiento de campo", 2,
    "Senku Ishigami, guardián de la sala secreta del Gremio, necesita datos de Valoria. Cruza el portal y abate 8 goblins, 6 draugr y 4 arañas de madera sombría.",
    acc("Apuntas en el cuaderno de Senku la forma en que cayó cada criatura") + "§aReconocimiento completado.§r Vuelve a la sala secreta y habla con §aSenku§r para recibir la siguiente fase.",
    [item(0, S, 20), item(1, "valoria:cleansing_vial", 3)], 800, completion=1, nextq=59,
    kills=[("Goblin", 8), ("Draugr", 6), ("Shadewood Spider", 4)])
Q[59] = quest(59, "Expedición a Valoria II: Muestreo profundo", 2,
    "Senku quiere muestras del interior de Valoria. Abate 3 trolls, 4 vagabundos del pantano y 5 carroñeros.",
    acc("El cuaderno ya casi no tiene páginas en blanco") + "§aMuestreo completado.§r Queda la última fase: §5el Nigromante§r. Senku te espera.",
    [item(0, S, 30), item(1, "valoria:cleansing_flask", 2), item(2, "valoria:healing_flask", 2)], 1500, completion=1, nextq=60,
    kills=[("Troll", 3), ("Swamp Wanderer", 4), ("Scavenger", 5)])
Q[60] = quest(60, "Expedición a Valoria III: El experimento final", 2,
    "La última fase del método de Senku: encuentra la cripta del Nigromante en Valoria y acaba con él. Después vuelve a la sala secreta.",
    acc("Senku examina tu informe, lo relee dos veces y se pone a reír") + SE +
    "¡Lo has hecho! Diez mil millones por ciento emocionante.\n\nAquí tienes tu recompensa: he estudiado cómo encajan los talismanes en el cuerpo humano y he abierto §bun hueco más para tus anillos§r. Pruébalo. Es ciencia.",
    [item(0, G, 3), item(1, "valoria:cleansing_elixir", 2)], 3000, completer=NPC, nextq=-1,
    kills=[("Necromancer", 1)])
Q[60] = Q[60].replace('"QuestCommand": ""', '"QuestCommand": "curios add ring @s 1"')

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in Q.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump({"uuid": "ae2695c5-2a52-4b78-9dc5-5927908c9ff9", "dialog": R,
           "lines": ["§aEsto se pone emocionante.", "Todo tiene una causa. Solo hay que medirla.", "*anota fórmulas en la pizarra*", "§7La ciencia no necesita milagros."]},
          open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", sorted(D), sorted(Q))
