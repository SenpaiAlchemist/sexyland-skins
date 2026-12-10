# -*- coding: utf-8 -*-
from gen import *
import json
O = OUT + "/corona"
AL = "§6§lEmperador Aldric:§r "
D = {}; Qd = {}
DOCIMP = artefacto("documento_imperial", "Documento Imperial Robado", "gold",
    ["Firmado por la mano de Aldric Valtherion.", "Lleva el sello de las Cuatro Coronas... roto.", "Devuélvelo al Emperador."])
EDICTO = book("Edicto del Emperador", "Aldric Valtherion", [
    P(H("♛ EDICTO DEL\nEMPERADOR ALDRIC\nVALTHERION ♛", "gold"), I("Dado en el Salón del Trono de Valdoria, bajo el sello de las Cuatro Coronas.")),
    P(C("PRIMERO. ", "gold", True), "La ley de la Corona es la única ley de Valdoria. Ni el púlpito ni la torre dictan sentencia sobre los súbditos del Imperio."),
    P(C("SEGUNDO. ", "gold", True), "Todo aquel que abastezca, oculte o ampare a quienes asaltan los caminos del reino será tratado como traidor, ", C("sea cual sea la casa a la que sirva", "dark_red"), "."),
    P(C("TERCERO. ", "gold", True), "Los documentos, sellos y emblemas de la Corona no se compran, no se copian y no se discuten. Quien los falsifique responderá ante mí. ", C("En persona.", "dark_red", True)),
    P(C("CUARTO. ", "gold", True), "La Catedral rezará por el reino. La Torre velará por sus grietas. Pero cuando falte el pan, se corte un camino o arda un barrio, ", C("será la Corona quien responda", "gold", True), ". Que nadie lo olvide."),
    P(I("El trono no pide permiso para reinar. Ni perdón por hacerlo.\n\n"), C("— Aldric Valtherion\nEmperador de Valdoria", "gold", True)),
], "Edicto del Emperador Aldric Valtherion", "gold", ["Bajo el sello de las Cuatro Coronas.", "De obligado cumplimiento en todo el reino."])
CRONICA = book("Crónica de la Cámara Real", "Cámara Real", [
    P(H("LA VOLUNTAD\nDEL TRONO", "gold"), I("Crónica de la Cámara Real — Sobre Aldric Valtherion")),
    P("Un emperador no puede permitirse el lujo de sentir ", C("cansancio ni desconcierto", "dark_red"), " frente a su corte."),
    P("Cuando Aldric Valtherion ocupa el estrado, cada palabra está medida para sostener el peso de Valdoria: la ley que ordena los gremios, la paz que evita que los barrios se incendien y la frontera que separa un reino soberano de un campo de ruinas."),
    P("Aldric sabe que la ", C("Catedral", "dark_red"), " mide las almas y que ", C("La Alta Concordia", "dark_aqua"), " mide las energías, pero es ", C("la Corona", "gold", True), " quien responde cuando falta el pan, se corta un camino o estalla una revuelta."),
    P("Por eso, cuando decide llamar a un agente a su presencia, no busca halagos: ", C("busca resultados que no dejen dudas sobre quién ostenta la autoridad suprema.", "gold", True)),
], "Crónica de la Cámara Real — La Voluntad del Trono", "gold", ["Crónica de la Cámara Real.", "Sobre Aldric Valtherion."])
ESTRIBO = book("Palabras en el Estribo", "Aldric Valtherion", [
    P(H("PALABRAS EN\nEL ESTRIBO\nDEL TRONO", "gold"), I("Fragmento atribuido a Aldric Valtherion.")),
    P("Es fácil juzgar a un gobernante desde la comodidad de un ", C("púlpito", "dark_red"), " o desde el silencio de una ", C("torre", "dark_aqua"), "."),
    P("Nadie de ellos tiene que responder cuando la cosecha se pierde, cuando un camino se corta o cuando la codicia de unos pocos amenaza con arrastrar a miles."),
    P("La Corona existe para que la ciudad tenga ", C("un eje, una ley y un escudo", "gold", True), ". Mientras haya quien defienda ese orden con hechos y no con promesas, ", C("Valdoria seguirá en pie.", "gold", True)),
], "Palabras en el Estribo del Trono", "gold", ["Fragmento atribuido a Aldric Valtherion."])
CORAZA = '{ %s, "Enchantments": [ { "id": "minecraft:protection", "lvl": 4s }, { "id": "minecraft:unbreaking", "lvl": 3s }, { "id": "minecraft:mending", "lvl": 1s } ] }' % nbt_display("Coraza de la Sentencia Imperial", "gold", ["Forjada para quien ejecuta la voluntad del trono.", "Lleva grabado el sello de las Cuatro Coronas."], True)

D[9960] = dialog(9960, "Aldric: Asuntos de la Corona",
    "§7§o(El Emperador apoya los codos en los brazos del trono y entrelaza los dedos)§r\n\n" + AL + "Habla. El tiempo de un emperador se mide en asuntos, no en horas.",
    [("♛ «Majestad, deseo enfrentarme a La Mano.»", 9821, ORO),
     ("♛ El Elixir y el duelo con La Mano", 9825, ORO),
     ("♛ La audiencia: «La Sentencia de la Corona»", 9961, ROJO),
     ("« Volver", 9130, GRIS), ("Retirarse con una reverencia", -1, GRIS)], sound="minecraft:block.bell.use")
D[9961] = dialog(9961, "Aldric: Audiencia real",
    "§7§o(Permanece en su estrado con porte sereno, firme y regio, observándote con una mirada grave que evalúa sin prisa)§r\n\n" + AL +
    "Plácido me ha informado de las sombras que se mueven en los márgenes, y Migi ha velado por que el nombre de la Corona no pierda su porte en la corte. Ambos coinciden en que has respondido cuando tocaba hacerlo.\n\n"
    "Pero una corona no se sostiene solo con informes ni ceremonias: §6se sostiene cuando nadie duda de que el trono golpea primero.",
    [("¿Qué amenaza os preocupa más en estos momentos, Majestad?", 9962, MORADO),
     ("✦ Decidme cuál es mi misión y la cumpliré.", 9963, ORO),
     ("No busco el favor de los reyes. Me retiro.", -1, GRIS)], sound="minecraft:item.goat_horn.sound.0", avq=[(AFTER, 51)])
D[9962] = dialog(9962, "Aldric: La visión del Emperador",
    "§7§o(Su voz es grave, pausada y cargada de autoridad)§r\n\n" + AL +
    "Valdoria está rodeada de intereses que no siempre sirven al bien común. Unos predican como si el cielo les perteneciera; otros calculan en la penumbra como si el reino fuera un tablero de pruebas.\n\n"
    "Y mientras tanto, alguien arma a los bandidos de mis caminos con ballestas sin marca y escribe en claves que mi Cancillería no conoce. Sé que el hilo lleva al otro lado del fuego: los saqueadores compran sus armas en los §cbastiones del Nether§r. Yo debo asegurar que la ley siga teniendo filo y que el orden no se quiebre bajo mis pies.",
    [("✦ Entendido. Decidme qué debo hacer.", 9963, ORO), ("Lo tendré presente, Majestad.", -1, GRIS)])
D[9963] = dialog(9963, "Aldric: La orden imperial",
    "§7§o(Señala el mapa del reino con gesto firme y decidido)§r\n\n" + AL +
    "Cruza al Nether y entra en un §cbastión§r. Abate a §e8 piglins§r, §e4 piglins brutos§r y §e6 hoglins§r que protegen el mercado de armas. Allí guardan un §6Documento Imperial§r robado de mi Cancillería: lo quiero de vuelta.\n\n"
    "Tráemelo junto con §e4 bloques de piedra negra dorada§r de sus muros: serán los sellos de su derrota. Demuestra que la voluntad de la Corona llega más lejos que las intrigas de quienes creen que el trono está débil.",
    [("♛ Por la Corona. Traeré los sellos y el documento.", 9964, ORO), ("Necesito prepararme antes de partir, Majestad.", -1, GRIS)], avq=[(CANSTART, 52)])
D[9964] = dialog(9964, "Aldric: La Sentencia de la Corona",
    "§7§o(Se pone en pie. Todo el salón se pone en pie con él)§r\n\n" + AL +
    "Que conste en el registro de esta audiencia: hoy la Corona dicta sentencia. Ve, y vuelve con ella cumplida.\n\n§e§lMisión aceptada:§r La Sentencia de la Corona",
    [("Por Valdoria.", -1, ORO)], quest=52, sound="minecraft:item.goat_horn.sound.2", avq=[(CANSTART, 52)])
Qd[52] = quest(52, "La Sentencia de la Corona I: El Bastión", 2,
    "El Emperador ordena golpear el mercado de armas de los saqueadores en un bastión del Nether. Abate a 8 piglins, 4 piglins brutos y 6 hoglins.",
    "§7§o(Tras el último bruto, en un cofre de oro sucio, encuentras un pergamino con el sello de las Cuatro Coronas partido en dos. La firma es la del Emperador)§r\n\n§6Has recuperado el Documento Imperial Robado.§r Arranca §e4 bloques de piedra negra dorada§r del bastión y llévaselo todo al Emperador Aldric Valtherion.",
    [item(0, G, 1), item(1, "minecraft:paper", 1, DOCIMP)], 2000, completion=1, nextq=53, kills=[("Piglin", 8), ("Piglin Brute", 4), ("Hoglin", 6)])
Qd[53] = quest(53, "La Sentencia de la Corona II: Los Sellos de la Derrota", 0,
    "Lleva al Emperador Aldric Valtherion, en el Salón del Trono, el Documento Imperial Robado y 4 bloques de piedra negra dorada.",
    "§7§o(Recibe el documento y los sellos con un asentimiento grave y medido. Lee la firma, la reconoce... y la acerca a una vela hasta que arde)§r\n\n" + AL +
    "Has cumplido como pocos lo harían. Que conste en palacio que sabes actuar cuando el reino lo exige.\n\n"
    "Toma esta recompensa en nombre de la Corona... y mantente alerta. Quienes ponen a prueba a Valdoria rara vez aprenden la lección al primer golpe.",
    [item(0, G, 5), item(1, "minecraft:netherite_chestplate", 1, CORAZA), item(2, "minecraft:written_book", 1, EDICTO)], 3000,
    completer="Aldric Valtherion", completion=0, items=[item(0, "minecraft:gilded_blackstone", 4), item(1, "minecraft:paper", 1, DOCIMP)], ignore_nbt=0)
for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump({"9130": options([("⚔ ¿Cuál es el propósito del Gremio y de los aventureros?", 9131, BLANCO),
    ("✦ ¿Qué dicen las leyes sobre la magia? (La Alta Concordia)", 9132, BLANCO),
    ("† ¿Qué es la gran espada de la plaza? (El Corazón de los Dioses)", 9133, BLANCO),
    ("♛ Asuntos de la Corona", 9960, ORO),
    ("Retirarse con una reverencia", -1, GRIS)])}, open(O + "/patch_aldric.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({"cronica": CRONICA, "estribo": ESTRIBO}, open(O + "/libros_aldric.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
