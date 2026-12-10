# -*- coding: utf-8 -*-
from gen import *
import json, os
O = OUT + "/torre"
TH = "§5§lGran Canciller Vaelen:§r "
D = {}; Qd = {}
MATRIZ = artefacto("matriz_sello", "Matriz de Sello Comprometida", "dark_purple",
    ["El corazón geométrico de un sello de la Torre.", "Sus líneas se retuercen solas cuando nadie mira.", "Llévala al Gran Canciller Vaelen Thorne."])
DIRECTIVA = book("Directiva del Canciller", "Vaelen Thorne", [
    P(H("DIRECTIVA DEL\nGRAN CANCILLER\nSOBRE LA\nCONTENCIÓN", "dark_purple"), I("Para todos los miembros de La Alta Concordia.\nDe obligado cumplimiento.")),
    P(C("I. ", "dark_purple", True), "Toda lectura de contención será verificada por dos manos distintas. Ningún registro, ", C("incluido el del Arcano Cassian", "dark_red"), ", se dará por válido con una sola firma."),
    P(C("II. ", "dark_purple", True), "Los márgenes quedan bajo vigilancia permanente. Ningún experimento se iniciará sin mi autorización escrita. ", C("Ninguno.", "dark_red", True)),
    P(C("III. ", "dark_purple", True), "Lo ocurrido no saldrá de la Torre. Ni la Corona ni la Catedral sabrán que nuestros archivos fueron tocados. La debilidad que no se conoce no puede ser explotada."),
    P(C("IV. ", "dark_purple", True), "No se aceptarán excusas. Un sello que falla es un sello mal calculado. Un miembro que falla es un miembro mal elegido. ", C("Corregiré ambos errores del mismo modo.", "dark_red")),
    P(I("La Concordia no sostiene este mundo a base de lamentos.\n\n"), C("— Vaelen Thorne\nGran Canciller de La Alta Concordia", "dark_purple", True)),
], "Directiva del Gran Canciller Sobre la Contención", "dark_purple", ["De obligado cumplimiento.", "Firmada por Vaelen Thorne."])
ESPADA = '{ %s, "Enchantments": [ { "id": "minecraft:sharpness", "lvl": 5s }, { "id": "minecraft:unbreaking", "lvl": 3s }, { "id": "minecraft:fire_aspect", "lvl": 1s } ] }' % nbt_display("Veredicto del Canciller", "dark_purple", ["Acero de la Torre templado en éter frío.", "No duda. No perdona. No se equivoca."], True)

D[9920] = dialog(9920, "Vaelen Thorne: El precio de la infalibilidad",
    "§7§o(Permanece erguido junto a su mesa, observándote con una calma fría y cortante mientras los trazados rúnicos del suelo emiten un leve zumbido)§r\n\n" + TH +
    "Cassian ha reunido suficientes datos como para confirmar lo que ya sospechaba: alguien ha forzado nuestros registros y ha dejado que los márgenes ardan para cubrir sus huellas.\n\n"
    "La Concordia no sostiene este mundo a base de excusas ni de lamentos. §5Si hay una grieta, se sella. Si hay algo que corrompe el equilibrio, se extirpa.",
    [("✦ ¿Qué ordenáis exactamente, Gran Canciller?", 9921, ORO),
     ("¿Creéis que viene de fuera de la Torre... o de alguien que conoce vuestros métodos?", 9922, MORADO),
     ("No pienso arriesgarme más por vuestros asuntos.", -1, GRIS)], sound="minecraft:block.beacon.power_select", avq=[(AFTER, 45)])
D[9921] = dialog(9921, "Vaelen Thorne: La orden de purga",
    "§7§o(Su tono es seco, preciso y sin concesiones)§r\n\n" + TH +
    "El foco más agresivo no está en Valdoria. Está donde el éter arde sin cauce: §cen las fortalezas del Nether§r. Ahí se alimenta la presión que llega a nuestros márgenes.\n\n"
    "Abate a §e6 blazes§r, §e6 esqueletos wither§r y §e6 cubos de magma§r para romper el foco. Entre sus restos aparecerá la §5Matriz de Sello§r comprometida. Tráemela junto con §e4 ojos de Ender§r: son los únicos núcleos capaces de contenerla mientras la reescribo.\n\n"
    "Hazlo con eficacia y sin rodeos. Los resultados son lo único que tiene peso aquí.",
    [("✔ Entendido. Traeré los núcleos y la matriz.", 9923, ORO), ("Necesito prepararme antes de marchar.", -1, GRIS)], avq=[(CANSTART, 46)])
D[9922] = dialog(9922, "Vaelen Thorne: El análisis",
    "§7§o(Entrecierra los ojos tras la máscara con frialdad calculada)§r\n\n" + TH +
    "Quien toca los engranajes de la Concordia sin permiso comete dos errores: subestima nuestra vigilancia y cree que el caos le obedecerá.\n\n"
    "No importa qué nombre use ni qué máscara lleve —§8§oy sí, soy consciente de la ironía§r—: quien intente fracturar nuestro orden pagará el precio completo.",
    [("✦ Bien. Decidme los objetivos exactos.", 9921, ORO), ("Lo tendré presente.", -1, GRIS)])
D[9923] = dialog(9923, "Vaelen Thorne: Purga en el Umbral Roto",
    "§7§o(Firma una orden sin mirarla y te la tiende. El lacre aún está caliente)§r\n\n" + TH +
    "Con esto, ningún miembro de la Torre te cerrará el paso. Si alguno lo intenta, quiero su nombre.\n\n§e§lMisión aceptada:§r Purga en el Umbral Roto",
    [("Así se hará, Gran Canciller.", -1, GRIS)], quest=46, sound="minecraft:block.respawn_anchor.set_spawn", avq=[(CANSTART, 46)])
Qd[46] = quest(46, "Purga en el Umbral Roto I: El Foco", 2,
    "El Gran Canciller ordena romper el foco de corrupción del Nether. Abate a 6 blazes, 6 esqueletos wither y 6 cubos de magma.",
    "§7§o(Al caer el último, el calor de la fortaleza parece retroceder un paso. Entre las cenizas flota un entramado de líneas de luz que se retuercen solas: la Matriz de Sello)§r\n\n§5Has recuperado la Matriz de Sello Comprometida.§r Consigue §e4 ojos de Ender§r y llévaselo todo al Gran Canciller Vaelen Thorne.",
    [item(0, G, 1), item(1, "minecraft:paper", 1, MATRIZ)], 1800, completion=1, nextq=47, kills=[("Blaze", 6), ("Wither Skeleton", 6), ("Magma Cube", 6)])
Qd[47] = quest(47, "Purga en el Umbral Roto II: La Matriz", 0,
    "Lleva al Gran Canciller Vaelen Thorne, en la Torre, la Matriz de Sello Comprometida y 4 ojos de Ender.",
    "§7§o(Recibe la matriz y los núcleos con gesto firme, asintiendo apenas antes de entregar la recompensa)§r\n\n" + TH +
    "Has cumplido sin fallar. Esto nos devuelve margen de maniobra y frena el avance de esa interferencia.\n\n"
    "Toma tu paga y este equipo. Mantente alerta... porque quien ha puesto a prueba a La Alta Concordia todavía no ha mostrado su última carta.",
    [item(0, G, 4), item(1, "minecraft:netherite_sword", 1, ESPADA), item(2, "minecraft:written_book", 1, DIRECTIVA)], 3000,
    completer="Vaelen Thorne", completion=0, items=[item(0, "minecraft:ender_eye", 4), item(1, "minecraft:paper", 1, MATRIZ)], ignore_nbt=0)
for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
p = json.load(open(O + "/patch.json", encoding="utf-8"))
p["9160"] = options([("Solo vengo a presentar mis respetos a la autoridad de la Torre.", 9161, BLANCO),
    ("Busco trabajo, información o instrucción mágica.", 9162, BLANCO),
    ("¿Por qué La Alta Concordia persigue con tanta dureza la magia sin licencia?", 9163, BLANCO),
    ("✦ ¿Qué es en verdad La Alta Concordia?", 9890, AZUL),
    ("✦ Los registros manipulados", 9920, ROJO),
    ("Disculpad la interrupción, Gran Canciller. Me retiro.", -1, GRIS)])
json.dump(p, open(O + "/patch.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
