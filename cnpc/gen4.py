# -*- coding: utf-8 -*-
from gen import *
import json, os
O = OUT + "/concordia"; os.makedirs(O + "/dialogs", exist_ok=True)
TH = "§5§lGran Canciller Vaelen:§r "; XO = "§3§lXoch:§r "
D = {}
D[9890] = dialog(9890, "Vaelen Thorne: La Alta Concordia",
    "§7§o(Cierra el tomo de plata con un chasquido. Por primera vez, la máscara lisa se gira por completo hacia ti)§r\n\n" + TH +
    "La Alta Concordia no es una iglesia ni una corte. No pedimos fe ni juramentos de vasallaje. Nacimos como un círculo de estudiosos y vigilantes que comprendieron lo que a otros les daba terror: §bel éter es una fuerza viva, indómita y peligrosa§r... pero puede ser encadenada si se conocen las leyes exactas de la geometría, la contención y la disciplina.\n\n"
    "La Corona impone leyes a los hombres. La Catedral exige obediencia a las almas. Nosotros vigilamos las grietas de la realidad, porque si nadie lo hace, ni el trono ni el altar sobrevivirán a una sola filtración.\n\n"
    "¿Secretismo, dices? Lo que el Emperador no sabe no puede ordenarlo. Lo que Mildr no sabe no puede condenarlo. §8§oEl silencio también es un sello.",
    [("¿Y vuestros colaboradores, Cassian y Xoch?", 9891, AZUL), ("« Volver", 9160, GRIS), ("Comprendo. Con permiso, Gran Canciller.", -1, GRIS)], sound="minecraft:block.enchantment_table.use")
D[9891] = dialog(9891, "Vaelen Thorne: Las piezas de la Torre",
    "§7§o(Junta las yemas de los dedos sobre la mesa. Su voz no cambia de tono)§r\n\n" + TH +
    "§bCassian§r es el filtro. Mide, registra, exige pruebas. Separa a los curiosos de quienes sirven para encargos serios. Su desconfianza es una virtud; su duda, a veces, un lastre.\n\n"
    "§3Xoch§r es el campo. Huele a ozono y a quemado, discute mis órdenes y luego las cumple mejor que nadie. Mientras otros archivan informes, él limpia lo que se sale de los círculos.\n\n"
    "¿Y yo? Yo decido qué zona se sacrifica, qué rumor se silencia y qué aventurero sin nombre se envía donde nadie más iría. §8§oAlguien tiene que hacerlo. Prefiero que sea quien no tiembla.",
    [("Sois implacable, Canciller.", 9892, MORADO), ("« Volver", 9160, GRIS), ("Me retiro.", -1, GRIS)])
D[9892] = dialog(9892, "Vaelen Thorne: Implacable",
    "§7§o(Una pausa larga. Sobre la mesa, la aguja de un astrolabio tiembla sin que nadie la toque)§r\n\n" + TH +
    "Implacable es el éter. Yo solo soy puntual.\n\n"
    "Hay quien en esta Torre dice que mi frialdad raya en lo inhumano. Que encerrar no es comprender. Que cada sello que cerramos es una caldera a la que le tapamos la válvula. §7§oQuizá tengan razón.§r Pero hasta hoy, Valdoria sigue en pie. Cuando deje de estarlo, podréis juzgarme. Si queda alguien para hacerlo.",
    [("« Volver", 9160, GRIS), ("Con permiso.", -1, GRIS)], sound="minecraft:block.respawn_anchor.ambient")
D[9893] = dialog(9893, "Xoch: La Torre por dentro",
    "§7§o(Se limpia las manos manchadas de tiza y ceniza en el delantal sin mucho éxito)§r\n\n" + XO +
    "¿La Torre por dentro? Arriba, en las cámaras altas, calculan equilibrios con plumas de plata y archivan informes que nadie lee. Abajo, aquí, se huele a ozono, las sondas fallan y los círculos revientan cuando menos te lo esperas.\n\n"
    "Te diré algo que no oirás en un discurso del Canciller: §cla contención perfecta no existe§r. Cada anomalía que encerramos sigue empujando. Solo tapamos presión en una caldera y rezamos —sí, rezamos, aunque Mildr no lo crea— para que aguante un día más.\n\n"
    "Y en los márgenes de la Torre se hacen experimentos que no constan en ningún registro. Yo los he visto salir mal. §8§oNo preguntes cuáles.",
    [("¿Y qué piensas de Thorne?", 9894, MORADO), ("¿Y de Cassian?", 9895, AZUL), ("« Volver", 9630, GRIS)], sound="minecraft:block.beacon.deactivate")
D[9894] = dialog(9894, "Xoch: Sobre el Canciller",
    "§7§o(Mira hacia el techo, como si pudiera ver a través de los pisos hasta el despacho de Thorne)§r\n\n" + XO +
    "Thorne no se equivoca casi nunca. Eso es lo que da miedo. Cuando decide que algo debe sellarse, se sella, aunque dentro quede alguien.\n\n"
    "Hay hechiceros en esta Torre que lo llaman inhumano a sus espaldas. Yo no. Yo creo que es exactamente humano: alguien que eligió no sentir para poder seguir firmando órdenes. §8§oY un día se le acabará la tinta.",
    [("« Otra pregunta", 9893, GRIS), ("Me voy.", -1, GRIS)])
D[9895] = dialog(9895, "Xoch: Sobre Cassian",
    "§7§o(Sonríe de medio lado, casi con cariño)§r\n\n" + XO +
    "Cassian es el único de arriba que baja de vez en cuando. Mide todo, lo apunta todo y no se cree nada hasta que lo ve tres veces. Me saca de quicio... y me ha salvado el pellejo más de una vez, cuando sus números dijeron que un círculo iba a reventar antes de que yo lo notara.\n\n"
    "Últimamente duerme poco. Dice que hay cosas en los registros que él no escribió. §8§oSi Cassian empieza a dudar de sus propios números, todos deberíamos preocuparnos.",
    [("« Otra pregunta", 9893, GRIS), ("Me voy.", -1, GRIS)])
for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
PATCH = {
 "9160": options([("Solo vengo a presentar mis respetos a la autoridad de la Torre.", 9161, BLANCO),
                  ("Busco trabajo, información o instrucción mágica.", 9162, BLANCO),
                  ("¿Por qué La Alta Concordia persigue con tanta dureza la magia sin licencia?", 9163, BLANCO),
                  ("✦ ¿Qué es en verdad La Alta Concordia?", 9890, AZUL),
                  ("Disculpad la interrupción, Gran Canciller. Me retiro.", -1, GRIS)]),
}
json.dump(PATCH, open(O + "/patch.json", "w", encoding="utf-8"), ensure_ascii=False)
LIBRO1 = book("El Dominio del Éter", "Archivos de la Torre", [
    P(H("SOBRE LA ALTA\nCONCORDIA Y EL\nDOMINIO DEL ÉTER", "dark_aqua"), I("Extracto de los archivos internos de la Torre.\nCopia no autorizada.")),
    P("La Alta Concordia no nació como una iglesia ni como una corte real, sino como un ", C("círculo de estudiosos y vigilantes", "dark_aqua"), " que entendieron algo que a otros les daba terror:"),
    P("el ", C("éter", "dark_purple", True), " es una fuerza viva, indómita y peligrosa, pero puede ser encadenada si se conocen las leyes exactas de la ", C("geometría", "dark_aqua"), ", la ", C("contención", "dark_aqua"), " y la ", C("disciplina", "dark_aqua"), "."),
    P("Mientras la Corona impone leyes sobre los hombres y la Catedral exige obediencia espiritual, la Torre sostiene una convicción más fría:"),
    P(C("si nadie vigila las grietas de la realidad, ni el trono ni el altar sobrevivirán a una filtración.", "dark_red", True)),
    P("Por eso La Alta Concordia opera en secreto, acumula artefactos y sellos, y mira con desdén tanto al ", C("fanatismo religioso", "gold"), " como a la ", C("ignorancia de los nobles", "gold"), ".\n\n", I("— Archivo de la Torre, sección restringida")),
], "Sobre La Alta Concordia y el Dominio del Éter", "dark_aqua", ["Extracto de los archivos internos de la Torre.", "Copia no autorizada."])
LIBRO2 = book("Advertencia de Contención", "Cámara de Contención", [
    P(H("ADVERTENCIA DE\nLA CÁMARA DE\nCONTENCIÓN", "dark_red"), I("Grabado en la puerta de la cámara inferior de la Torre.")),
    P("Quien entra en la Torre buscando ", C("maravillas", "dark_aqua"), " suele salir encontrando ", C("responsabilidades", "dark_red", True), "."),
    P("El éter no es un regalo ni una bendición: es una corriente que responde al pulso de quien la canaliza y ", C("castiga cualquier descuido", "dark_red"), "."),
    P("La Concordia no promete milagros.\n\nPromete ", C("orden", "dark_aqua", True), ", ", C("silencio", "dark_aqua", True), " y ", C("contención", "dark_aqua", True), "...\n\n", C("...mientras los sellos aguanten.", "dark_red", True)),
], "Advertencia de la Cámara de Contención", "dark_red", ["Grabado en la puerta de la cámara inferior.", "Léelo antes de cruzar."])
json.dump({"l1": LIBRO1, "l2": LIBRO2}, open(O + "/libros.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
