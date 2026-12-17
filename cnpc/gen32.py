# -*- coding: utf-8 -*-
# Camino del Campeon: tras la prueba de Guts (88) -> acertijo de la sala oculta (122) -> Senku y el Colapso Elemental en Valoria (123-125)
# Completar 125 es requisito para la prueba de Gojo (91). Dialogos 10330-10334.
from gen import *
from cnpcfmt import fmt
import os, re
O = OUT + "/campeon"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Qd = {}
def acc(t): return "§7§o(" + t + ")§r\n\n"
SE = "§a§lSenku:§r "; GU = "§4§lGuts:§r "
SENKU_R, HUB = 10110, 10117

ACERTIJO = ("«Bajo el techo de los que viven del barro, hay una sala que no figura en ningún registro.\n"
            "Allí el fuego arde verde y no calienta, las arañas tejen sobre libros que nadie lee\n"
            "y un muerto vigila sentado sin levantarse jamás.\n"
            "Quien la guarda no reza ni conjura: mide.\n"
            "Encuéntrala, y quien mide te dirá qué te falta para ser Campeón.»")

# ---- Senku ----
D[10330] = dialog(10330, "Senku: El acertijo resuelto",
    acc("Deja la tiza a medio trazo y se gira despacio. Por primera vez, parece sorprendido de verdad") + SE +
    "Vaya. Has resuelto el acertijo de Guts. Fuego verde, telarañas, un esqueleto sentado... Diez mil millones de puntos por observación.\n\n"
    "Guts no te mandó aquí por casualidad. Para ser §6§lCampeón del Gremio§r no basta con matar monstruos grandes: hay que entender §5qué rompió Valoria§r. "
    "Y para eso necesito a alguien capaz de volver vivo de lo más hondo de aquel mundo.\n\n"
    "§7Esto no es una expedición de reconocimiento. Esto es el experimento definitivo.",
    [("🧪 Contadme el experimento.", 10331, VERDE), ("Volver", SENKU_R, GRIS)],
    sound="minecraft:block.brewing_stand.brew", avq=[(ACTIVE, 122)])
D[10331] = dialog(10331, "Senku: El Colapso Elemental",
    acc("Borra la pizarra entera y dibuja cuatro círculos unidos por grietas") + SE +
    "El Colapso Elemental no fue un accidente. Tierra, agua, carne y cristal se §ccorrompieron a la vez§r, y eso solo pasa si alguien lo provoca.\n\n"
    "§f1. Los Guardianes Rotos:§r abate al §6Gólem de la Naturaleza§r, al §6Gólem del Río§r y a §62 Trolls Corruptos§r. Necesito saber cómo se pudrieron.\n"
    "§f2. El Corazón Corrupto:§r acaba con el §5Cristal Maligno§r, con el §5Nigromante§r y con el §5Devorador§r. Ahí está la fuente.\n"
    "§f3. Las Pruebas:§r tráeme el §dtrofeo del Cristal Maligno§r, §d8 gemas de ámbar§r y §d8 gemas de zafiro§r de Valoria.\n\n"
    "§7Lleva viales de limpieza. Muchos. Y no vayas solo: esto es serio.\n\n§e§lMisión aceptada:§r El Colapso Elemental",
    [("Volveré con los datos.", -1, VERDE)], quest=123, sound="minecraft:item.book.page_turn", avq=[(CANSTART, 123)])
D[10332] = dialog(10332, "Senku: Informe del Colapso",
    acc("Consulta el cuaderno") + SE +
    "Recuerda el orden: §fGuardianes Rotos§r (Gólem de la Naturaleza, Gólem del Río y 2 Trolls Corruptos), luego §fel Corazón Corrupto§r (Cristal Maligno, Nigromante y Devorador) "
    "y por último §flas pruebas§r: trofeo del Cristal Maligno, 8 ámbar y 8 zafiros, §aen tu inventario, no en la mochila§r.",
    [("Volver", SENKU_R, GRIS)], avq=[(AFTER, 122), (BEFORE, 125)])
D[10333] = dialog(10333, "Senku: El experimento completado",
    acc("Escribe tu nombre en lo alto de la pizarra, dentro de un círculo doble") + SE +
    "El Colapso Elemental: §aexplicado§r. Ya sabes más de Valoria que toda la Torre junta.\n\n"
    "Ve a ver a §bSatoru Gojō§r. Ya no tiene excusa para negarte el último escalón.",
    [("Volver", SENKU_R, GRIS)], avq=[(AFTER, 125)])

# ---- Misiones ----
Qd[122] = quest(122, "El Camino del Campeón: El acertijo de Guts", 1,
    "Guts te ha dejado un acertijo. Resuélvelo, encuentra la sala oculta del Gremio y habla con quien la guarda:\n\n" + ACERTIJO,
    "§aHas encontrado la sala oculta.§r Escucha lo que tiene que decirte §aSenku Ishigami§r.",
    [], 1000, completion=1)
Qd[122] = Qd[122].replace('"ModRev": 18', '"ModRev": 18, "QuestDialogs": [ { "Integer": 10330, "Slot": 0 } ]', 1)
Qd[123] = quest(123, "El Colapso Elemental I: Los Guardianes Rotos", 2,
    "Senku necesita saber cómo se corrompieron los guardianes de Valoria. Abate al Gólem de la Naturaleza, al Gólem del Río y a 2 Trolls Corruptos.",
    acc("Los restos de los gólems están llenos de vetas negras, como raíces de algo que crecía dentro") + "§aGuardianes abatidos.§r Ahora ve al corazón del Colapso: §5Cristal Maligno, Nigromante y Devorador§r.",
    [], 3000, completion=1, nextq=124, kills=[("Nature Golem", 1), ("River Golem", 1), ("Corrupted Troll", 2)])
Qd[124] = quest(124, "El Colapso Elemental II: El Corazón Corrupto", 2,
    "La fuente de la corrupción está en lo más hondo de Valoria. Acaba con el Cristal Maligno, el Nigromante y el Devorador.",
    acc("Cuando cae el último, la nihilidad del aire se aclara un instante, como si Valoria respirara por primera vez en siglos") +
    "§aEl corazón del Colapso ha caído.§r Lleva a §aSenku§r el §dtrofeo del Cristal Maligno§r, §d8 gemas de ámbar§r y §d8 gemas de zafiro§r.",
    [], 5000, completion=1, nextq=125, kills=[("Wicked Crystal", 1), ("Necromancer", 1), ("Devourer", 1)])
Qd[125] = quest(125, "El Colapso Elemental III: Las Pruebas", 0,
    "Entrega a Senku Ishigami, en la sala oculta del Gremio, el trofeo del Cristal Maligno, 8 gemas de ámbar y 8 gemas de zafiro de Valoria.",
    acc("Senku examina el trofeo con una lupa durante un minuto entero. Luego se ríe, a carcajadas") + SE +
    "¡Lo sabía! El cristal no corrompió Valoria: §5lo usaron para corromperla§r. Alguien abrió una grieta desde §fnuestro§r lado. Diez mil millones por ciento seguro.\n\n"
    "Tu nombre se queda en la pizarra de los aciertos, Campeón en ciernes. §bGojō§r ya no puede negarte la última prueba.",
    [item(0, G, 10)], 10000, completer="Senku Ishigami", completion=0,
    items=[item(0, "valoria:wicked_crystal_boss_trophy", 1), item(1, "valoria:amber_gem", 8), item(2, "valoria:sapphire_gem", 8)])

# ---- Parches sobre la cadena de rangos (Guts 88 -> 122; Gojo 10274 requiere 125) ----
R = OUT + "/rangos"
q88 = open(R + "/quests/88.json", encoding="utf-8").read()
q88 = re.sub(r'"NextQuestId": -?\d+', '"NextQuestId": 122', q88)
q88 = q88.replace("Ve a ver a Edergart: ya puedes pedir el rango.",
    "Ve a ver a Edergart: ya puedes pedir el rango.\\n\\nY otra cosa. Si algún día quieres ser Campeón, hay alguien en este Gremio que tienes que conocer. No te diré dónde. Resuelve esto:\\n\\n" + ACERTIJO.replace("\n", "\\n"))
D_88 = q88
g = open(R + "/dialogs/10274.json", encoding="utf-8").read()
g = re.sub(r'"AvailabilityQuest2": 0', '"AvailabilityQuest2": 1', g, count=1)
g = re.sub(r'"AvailabilityQuest2Id": -1', '"AvailabilityQuest2Id": 125', g, count=1)
e = open(R + "/dialogs/10076.json", encoding="utf-8").read()
e = e.replace("[Requiere rango:", "[Requiere: haber completado el Colapso Elemental de Senku · Requiere rango:", 1)

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
open(O + "/quests/88.json", "w", encoding="utf-8").write(D_88)
open(O + "/dialogs/10274.json", "w", encoding="utf-8").write(g)
open(O + "/dialogs/10076.json", "w", encoding="utf-8").write(e)
print("ok", sorted(D), sorted(Qd))
