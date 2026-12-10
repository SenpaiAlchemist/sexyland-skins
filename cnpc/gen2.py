# -*- coding: utf-8 -*-
from gen import *
import json, os
O = OUT + "/parte3"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D2 = {}; Q2 = {}
MILDR = "§6§lSumo Sacerdote Mildr:§r "

PERGAMINO = artefacto("pergamino_marcado", "Pergamino Marcado", "dark_red",
    ["Piel curtida con un ojo sin párpado a fuego.", "Huele a incienso quemado al revés.", "Llévalo al Sumo Sacerdote Mildr."])

EDICTO = book("Edicto de Vigilancia", "Sumo Sacerdote Mildr", [
    P(H("✠ EDICTO DE\nVIGILANCIA DE\nLA CATEDRAL ✠", "dark_red"), I("Dado en la casa del Dios Supremo, por mano del Sumo Sacerdote Mildr.")),
    P(C("PRIMERO. ", "dark_red", True), "Toda nota, marca o símbolo con la forma de un ojo sin párpado será entregada al templo sin ser leída en voz alta. Quien la guarde, la copie o la difunda será tenido por cómplice de herejía."),
    P(C("SEGUNDO. ", "dark_red", True), "Ninguna reliquia hallada bajo tierra saldrá de Valdoria sin pasar antes por el altar. Tampoco hacia la Torre. ", C("Especialmente hacia la Torre.", "dark_red")),
    P(C("TERCERO. ", "dark_red", True), "Las criptas selladas quedan bajo custodia de la Catedral. Los Centinelas de la Fe que encuentren a un hechicero en ellas lo conducirán ante mí, con o sin licencia del Gran Canciller."),
    P(C("CUARTO. ", "dark_red", True), "Se recuerda a los fieles que la duda es la puerta por la que entra el mal. Quien sienta temblar la tierra, que rece. Quien sienta temblar su fe, que venga al templo antes de que sea tarde."),
    P(I("En tiempos de incertidumbre, la disciplina y la obediencia son el único refugio firme.\n\n"), C("— Mildr\nSumo Sacerdote de Valdoria", "gold", True)),
], "Edicto de Vigilancia de la Catedral", "dark_red", ["Firmado por el Sumo Sacerdote Mildr.", "Huele a cera y a sospecha."])

ESCUDO = '{ %s, "Enchantments": [ { "id": "minecraft:unbreaking", "lvl": 3s }, { "id": "minecraft:mending", "lvl": 1s } ] }' % nbt_display("Escudo Consagrado de la Vigilia", "gold", ["Bendecido sobre la ceniza del altar.", "Ningún susurro atraviesa su madera."], True)

D2[9880] = dialog(9880, "Mildr: Ceniza sobre el altar",
    "§7§o(Te observa con gravedad solemne, sosteniendo un incensario. El aire del templo parece más pesado que de costumbre, y hay ceniza fresca sobre el altar)§r\n\n" + MILDR +
    "La piedra recuerda lo que los hombres olvidan, y bajo esta ciudad algo ha empezado a removerse. Los murmullos llegan hasta los peldaños del altar: sombras que susurran dudas, marcas impías y temores que corroen el espíritu de Valdoria.\n\n"
    "Y ahora me dicen que la Torre ha tenido en sus manos un fragmento del Sello... sin consultar a esta casa. No permitiremos que el miedo ni la herejía dicten el destino de este pueblo. ¿Estás dispuesto a actuar en nombre del orden y la pureza?",
    [("✝ Decidme qué ocurre. ¿Qué necesitáis que haga?", 9881, ORO),
     ("¿Teméis que sea obra de La Alta Concordia... o de algo peor?", 9882, BLANCO),
     ("No vengo a recibir sermones. Me retiro.", -1, GRIS)], sound="minecraft:block.fire.extinguish", avq=[(AFTER, 37)])
D2[9881] = dialog(9881, "Mildr: La consagración",
    "§7§o(Su voz adquiere un filo firme e inexorable)§r\n\n" + MILDR +
    "Las palabras no bastan cuando la corrupción asoma. Ve a las cuevas, criptas y ruinas fuera de las murallas y abate a los que acechan en la oscuridad: §e6 zombis§r, §e5 esqueletos§r y §e3 ahogados§r de los ríos y lagos, donde el agua oculta los cuerpos.\n\n"
    "Entre ellos encontrarás un §4Pergamino Marcado§r: no lo leas. Tráemelo junto con §e3 bloques de arena de almas§r de las tierras de los condenados. Entregaremos esos restos a la consagración y apagaremos este foco antes de que se extienda.",
    [("✔ Acepto el encargo. Traeré esos restos.", 9883, ORO), ("Debo prepararme antes. Volveré.", -1, GRIS)], avq=[(CANSTART, 40)])
D2[9882] = dialog(9882, "Mildr: La sospecha",
    "§7§o(Entrecierra los ojos con severidad)§r\n\n" + MILDR +
    "Durante demasiado tiempo se ha jugado con fuerzas que nadie debería tocar. La Torre habla de éter y contención, pero cada vez que algo se quiebra bajo tierra, el desorden llama a nuestras puertas.\n\n"
    "Vaelen Thorne quiere que el pueblo crea que solo sus astrolabios pueden entender lo que late bajo la plaza. Si lo consigue, mañana reclamará las criptas. Pasado, el altar. §7§oLa fe sostiene lo que el orgullo humano termina agrietando.",
    [("Comprendo vuestra postura. Decidme cómo procedemos.", 9881, ORO), ("Ya veo. Nos veremos más adelante.", -1, GRIS)])
D2[9883] = dialog(9883, "Mildr: Ceniza Sobre el Altar",
    "§7§o(Traza una señal sagrada sobre tu frente con el pulgar manchado de ceniza)§r\n\n" + MILDR +
    "Que esta ceniza te recuerde a quién sirves cuando estés allí abajo. Y si la oscuridad te habla con voz amable... es entonces cuando más debes desconfiar.\n\n§e§lMisión aceptada:§r Ceniza Sobre el Altar",
    [("Que el Dios Supremo me guarde.", -1, ORO)], quest=40, sound="minecraft:block.bell.use", avq=[(CANSTART, 40)])

Q2[40] = quest(40, "Ceniza Sobre el Altar I: La Mancha", 2,
    "Mildr exige purgar los focos de corrupción fuera de las murallas. Abate a 6 zombis, 5 esqueletos y 3 ahogados.",
    "§7§o(Entre los restos del último caído hay una piel curtida, enrollada y atada con un cordel negro. A través del cuero se adivina un ojo marcado a fuego. Está caliente)§r\n\n§4Has encontrado el Pergamino Marcado.§r No lo leas. Reúne §e3 bloques de arena de almas§r y llévaselo todo al Sumo Sacerdote Mildr, en la Catedral.",
    [item(0, S, 15), item(1, "minecraft:paper", 1, PERGAMINO)], 900, completion=1, nextq=41, kills=[("Zombie", 6), ("Skeleton", 5), ("Drowned", 3)])
Q2[41] = quest(41, "Ceniza Sobre el Altar II: La Consagración", 0,
    "Lleva al Sumo Sacerdote Mildr, en la Catedral, el Pergamino Marcado y 3 bloques de arena de almas.",
    "§7§o(Mildr arroja el pergamino al brasero sin desenrollarlo. Las llamas se vuelven moradas un instante y, por encima del crepitar, juras oír una risa muy lejana. Mildr no parpadea)§r\n\n" + MILDR +
    "Has cumplido. Que esto sirva para contener la mancha antes de que gane terreno.\n\nToma tu recompensa y guarda este edicto: mañana se leerá en todas las plazas. Recuerda que en tiempos de incertidumbre, la disciplina y la obediencia son el único refugio firme.",
    [item(0, G, 2), item(1, "minecraft:shield", 1, ESCUDO), item(2, "minecraft:potion", 3, potion("Agua Bendita de la Vigilia")), item(3, "minecraft:written_book", 1, EDICTO)], 1800,
    completer="Mildr", completion=0, items=[item(0, "minecraft:soul_sand", 3), item(1, "minecraft:paper", 1, PERGAMINO)], ignore_nbt=0)

for k, v in D2.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Q2.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump({"9840": options([("✝ Decidme qué necesitáis. Bajaré a las criptas.", 9841, ORO),
    ("¿Qué dicen exactamente esas notas?", 9842, BLANCO),
    ("✝ La ceniza sobre el altar", 9880, ROJO),
    ("Hablemos de la espada de la plaza.", 9112, BLANCO),
    ("« Volver", 9110, GRIS), ("Retirarse", -1, GRIS)])}, open(O + "/patch.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", list(D2), list(Q2))
