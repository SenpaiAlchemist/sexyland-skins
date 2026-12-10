# -*- coding: utf-8 -*-
from gen import *
import json
O = OUT + "/corona"
MG = "§d§lMigi:§r "
D = {}; Qd = {}
RELICARIO = '{ "sexyland": { "artefacto": "relicario_ceremonial" }, %s, "Enchantments": [ { "id": "minecraft:unbreaking", "lvl": 1s } ], "HideFlags": 1 }' % nbt_display("Relicario Ceremonial de la Corona", "gold",
    ["Cofre de oro y esmalte con el sello de los Valtherion.", "Contiene el cetro de las audiencias reales.", "Llévalo a Migi, en Palacio."])
TRATADO = book("Tratado de Ceremonia", "Migi", [
    P(H("TRATADO DE\nCEREMONIA Y\nAUTORIDAD\nIMPERIAL", "gold"), I("Por Migi, Maestro de Ceremonias de la Corte de Valdoria.")),
    P(C("Sobre la pompa\n\n", "gold", True), "Muchos necios creen que la pompa es vanidad. No entienden nada. Una procesión bien ordenada dice más que mil edictos: ", C("dice que hay alguien al mando", "dark_red"), "."),
    P(C("Sobre el silencio de los nobles\n\n", "gold", True), "Un noble no se calla por respeto. Se calla cuando el trono brilla tanto que cualquier queja suena ridícula. ", C("El brillo es una mordaza de oro.", "dark_red")),
    P(C("Sobre las otras casas\n\n", "gold", True), "En cuanto un reino deja de mostrar grandeza en público, la ", C("Catedral", "dark_red"), " reclama la voz moral y ", C("La Alta Concordia", "dark_aqua"), " presume de sostenerlo todo en secreto."),
    P(C("Sobre el Emperador\n\n", "gold", True), "Su Majestad ", C("Aldric Valtherion", "gold"), " no necesita desenvainar para ser obedecido. Le basta con aparecer, en el momento justo, rodeado de los símbolos justos."),
    P("Por eso cada insignia, cada estandarte y cada relicario importan. ", C("Un emblema perdido en el barro es una grieta en la muralla.", "dark_red", True), "\n\n", I("— Migi")),
], "Tratado de Ceremonia y Autoridad Imperial", "gold", ["Por Migi, Maestro de Ceremonias.", "Sobre el brillo como arma política."])
YELMO = '{ %s, "Enchantments": [ { "id": "minecraft:protection", "lvl": 4s }, { "id": "minecraft:unbreaking", "lvl": 3s }, { "id": "minecraft:thorns", "lvl": 2s } ] }' % nbt_display("Yelmo de la Guardia Ceremonial", "gold", ["Regalo de la Corona por servicios a la dignidad del trono.", "Brilla incluso sin sol."], True)

D[9950] = dialog(9950, "Migi: La fachada de oro y hierro",
    "§7§o(Ajusta los pliegues de su vestimenta con gesto impecable, aunque su mirada refleja una irritación contenida)§r\n\n" + MG +
    "Plácido suele conformarse con saber quién mueve los hilos en la oscuridad, pero yo tengo que responder ante quienes miran el trono a plena luz del día.\n\n"
    "Si los emblemas de la Corona acaban tirados en el barro de los caminos, los nobles empiezan a hacer preguntas incómodas y el pueblo duda de quién manda en Valdoria.",
    [("¿Qué ha ocurrido exactamente con esos emblemas, Migi?", 9951, MORADO),
     ("✦ Dime dónde están y qué hay que recuperar.", 9952, ORO),
     ("El protocolo de palacio no es asunto mío.", -1, GRIS)], sound="minecraft:block.bell.use", avq=[(AFTER, 49)])
D[9951] = dialog(9951, "Migi: El valor del prestigio",
    "§7§o(Su tono se vuelve firme, casi cortante bajo la cortesía palaciega)§r\n\n" + MG +
    "Los mismos asaltantes que Plácido persigue interceptaron el envío ceremonial para la próxima audiencia: los §6estandartes§r de la guardia y el §6Relicario de la Corona§r, con el cetro de las audiencias dentro.\n\n"
    "Muchos necios creen que la pompa es vanidad. No entienden nada. El Emperador Aldric sabe que en cuanto un reino deja de mostrar grandeza en público, la Catedral reclama la voz moral y La Alta Concordia presume de sostenerlo todo en secreto. §6El prestigio es un escudo tan real como cualquier muralla.",
    [("✦ Comprendo. Vamos con los detalles del encargo.", 9952, ORO), ("Lo tendré presente.", -1, GRIS)])
D[9952] = dialog(9952, "Migi: El encargo",
    "§7§o(Señala un sello imperial sobre su mesa con elegancia severa)§r\n\n" + MG +
    "Los asaltantes se refugian en los puestos de vigía y en las ruinas de los caminos. Abate a §e10 saqueadores§r y §e5 vindicadores§r que profanan el paso: entre ellos aparecerá el §6Relicario§r.\n\n"
    "Tráemelo junto con §e3 estandartes§r de los suyos —los que ondean sus capitanes—: los quemaremos en la plaza el día de la audiencia, para que todos vean lo que le pasa a quien se burla del trono.",
    [("✔ Acepto. Recuperaré los estandartes y el relicario.", 9953, ORO), ("Debo preparar mi equipo antes.", -1, GRIS)], avq=[(CANSTART, 50)])
D[9953] = dialog(9953, "Migi: El Peso del Protocolo",
    "§7§o(Hace una reverencia exacta, ni un grado más de lo debido)§r\n\n" + MG +
    "La audiencia es en siete días. No me hagas cambiar el protocolo: odio cambiar el protocolo.\n\n§e§lMisión aceptada:§r El Peso del Protocolo",
    [("Llegaré a tiempo.", -1, GRIS)], quest=50, sound="minecraft:item.goat_horn.sound.1", avq=[(CANSTART, 50)])
Qd[50] = quest(50, "El Peso del Protocolo I: Los Asaltantes", 2,
    "Migi necesita recuperar el envío ceremonial. Abate a 10 saqueadores y 5 vindicadores en los caminos, puestos de vigía o mansiones.",
    "§7§o(Bajo el último asaltante, envuelto en una capa sucia, brilla un cofrecillo de oro y esmalte con el sello de los Valtherion. Está intacto)§r\n\n§6Has recuperado el Relicario Ceremonial de la Corona.§r Consigue §e3 estandartes§r de los saqueadores y llévaselo todo a Migi, en Palacio.",
    [item(0, S, 20), item(1, "minecraft:knowledge_book", 1, RELICARIO)], 1200, completion=1, nextq=51, kills=[("Pillager", 10), ("Vindicator", 5)])
Qd[51] = quest(51, "El Peso del Protocolo II: Los Emblemas", 0,
    "Lleva a Migi, en Palacio, el Relicario Ceremonial de la Corona y 3 estandartes de los saqueadores.",
    "§7§o(Inspecciona los estandartes y el relicario con evidente satisfacción, recuperando su porte sereno. Abre el cofrecillo: el cetro está dentro, sin un rasguño)§r\n\n" + MG +
    "Impecable. Con esto en su sitio, nadie en la corte tendrá excusa para dudar de la firmeza del trono.\n\n"
    "Toma tu paga y este presente en nombre de la Corona. Has demostrado entender que el orden también se defiende con dignidad.",
    [item(0, G, 3), item(1, "minecraft:diamond_helmet", 1, YELMO), item(2, "minecraft:written_book", 1, TRATADO)], 1700,
    completer="Migi", completion=0, items=[item(0, "minecraft:white_banner", 3), item(1, "minecraft:knowledge_book", 1)], ignore_nbt=1)
for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump({"9620": options([("✦ Soy todo oídos, Migi. ¿Qué ha ocurrido en palacio?", 9621, ORO),
    ("¿Por qué es tan importante mantener las apariencias en esta corte?", 9623, BLANCO),
    ("✦ ¿Qué tal fue la audiencia, Migi?", 9626, ORO),
    ("✦ Los emblemas de la Corona", 9950, ROJO),
    ("No tengo tiempo para asuntos de etiqueta. Adiós.", -1, GRIS)])}, open(O + "/patch_migi.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
