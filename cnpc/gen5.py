# -*- coding: utf-8 -*-
from gen import *
import json, os
O = OUT + "/torre"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
CAS = "§b§lArcano Cassian:§r "
D = {}; Qd = {}

REGISTRO = artefacto("registro_arrancado", "Registro Arrancado del Anexo", "dark_aqua",
    ["Hojas arrancadas con prisa, no con garras.", "Parte de la tinta ha sido raspada a cuchillo.", "Llévalo al Arcano Cassian."])
SELLO_ALT = artefacto("sello_alterado", "Sello de Contención Alterado", "dark_aqua",
    ["Un sello de la Torre... con un glifo de más.", "Alguien lo ha reescrito a mano.", "Llévalo al Arcano Cassian."])

LIBRO_ANEXO = book("Lo Que Calla la Torre", "Arcano Cassian", [
    P(H("LO QUE CALLA\nLA TORRE", "dark_aqua"), I("Notas del Arcano Cassian sobre el Anexo Olvidado.\nNo archivar.")),
    P("El Anexo se selló hace treinta y un años. El registro oficial dice: ", C("«derrumbe estructural»", "dark_gray"), ". No hubo derrumbe. Las vigas siguen en pie."),
    P("Allí se hacían los experimentos de los márgenes: círculos sin cauce, éter sin contener, ", C("voluntarios sin nombre", "dark_red"), ". Cuando algo salió mal, no se cerró la anomalía. ", C("Se cerró la puerta.", "dark_red", True)),
    P("Las páginas que faltan no las arrancó una bestia. Los cortes son rectos y la tinta se raspó con cuchillo. Quien lo hizo sabía exactamente qué hojas buscar."),
    P("Lo más inquietante: las fechas raspadas coinciden con las de los informes de Xoch. ", C("Alguien quiere que, si este anexo se abre, el nombre que aparezca sea el suyo.", "dark_red")),
], "Lo Que Calla la Torre", "dark_aqua", ["Notas del Arcano Cassian.", "Sobre el Anexo Olvidado de la Torre."])

SABOTAJE = book("El Sabotaje del Archivo", "Arcano Cassian", [
    P(H("EL SABOTAJE\nDEL ARCHIVO", "dark_red"), I("Informe reservado del Arcano Cassian.\nCopia única. No para el Gran Canciller... todavía.")),
    P(C("1. ", "dark_aqua", True), "Las anomalías de los márgenes no nacieron de un error de Xoch. Había ", C("focos activos", "dark_red"), " alimentando la inestabilidad, colocados con conocimiento de la teoría de la Concordia."),
    P(C("2. ", "dark_aqua", True), "El Sello de Contención hallado en el foco es auténtico de la Torre, pero tiene un ", C("glifo añadido a mano", "dark_red"), ". No debilita el sello: lo hace ", C("mentir", "dark_red", True), ". Sus lecturas dicen «estable» mientras la presión crece."),
    P(C("3. ", "dark_aqua", True), "Los registros alterados usan mi propia caligrafía. O alguien la imita a la perfección... o alguien tiene acceso a mis plumas, mis tintas y mis horas."),
    P(C("4. ", "dark_aqua", True), "Conclusión: la Torre no es infalible. ", C("Alguien está dentro de nuestros archivos.", "dark_red", True), " Si lo hago público, la Corona y Mildr exigirán abrir la Torre. Si lo callo, seré cómplice."),
    P(I("Nota al margen, con letra temblorosa:\n«¿Y si no está dentro? ¿Y si nunca necesitó entrar?»")),
], "El Sabotaje del Archivo", "dark_red", ["Informe reservado del Arcano Cassian.", "Pone en duda la infalibilidad de la Torre."])

GREBAS = '{ %s, "Enchantments": [ { "id": "minecraft:protection", "lvl": 3s }, { "id": "minecraft:unbreaking", "lvl": 3s } ] }' % nbt_display("Grebas del Archivista", "dark_aqua", ["Halladas en el Anexo Olvidado.", "Huelen a polvo y a tinta vieja."], True)
CORAZA = '{ %s, "Enchantments": [ { "id": "minecraft:protection", "lvl": 4s }, { "id": "minecraft:unbreaking", "lvl": 3s } ] }' % nbt_display("Coraza del Registro", "dark_aqua", ["Placas grabadas con glifos de contención.", "Ninguna lectura falsa la engaña."], True)

# ---------- hub de Cassian ----------
D[9900] = dialog(9900, "Cassian: Asuntos de la Torre",
    "§7§o(Cassian cierra la puerta de su gabinete con llave antes de hablar. Sobre la mesa, tres registros abiertos y una pluma que no ha dejado de gotear)§r\n\n" + CAS +
    "Aquí no hablamos de licencias ni de saludos. Aquí hablamos de lo que la Torre no escribe en sus informes oficiales. ¿Qué te trae?",
    [("✦ El informe del fragmento", 9854, MORADO),
     ("✦ Las anomalías de los registros", 9858, MORADO),
     ("✦ El Anexo Olvidado", 9905, AZUL),
     ("✦ Las hojas arrancadas no fueron un accidente...", 9910, ROJO),
     ("« Volver", 9170, GRIS),
     ("Me marcho.", -1, GRIS)], sound="minecraft:block.wooden_door.close", avq=[(AFTER, 37)])

# ---------- Lo Que Calla la Torre ----------
D[9905] = dialog(9905, "Cassian: El Anexo Olvidado",
    "§7§o(Despliega un plano amarillento de la Torre. Hay un ala entera tachada con tinta negra)§r\n\n" + CAS +
    "Después de lo del fragmento revisé los planos antiguos. La Torre tiene un §bAnexo§r que no aparece en ningún registro desde hace treinta y un años. Oficialmente: «derrumbe estructural». Extraoficialmente... nadie quiere hablar de él.\n\n"
    "He conseguido entrar en el índice del archivo. Faltan páginas. Arrancadas. Y lo que quedó dentro del Anexo lleva tres décadas sin nadie que lo vigile.\n\n"
    "Las entradas viejas del Anexo dan a las galerías de piedra que hay bajo las fortalezas abandonadas. Está infestado: §epececillos de plata§r en los muros y §eesqueletos§r de quienes no salieron. Abate a §e10 pececillos§r y §e6 esqueletos§r y busca lo que queda del registro. Después tráemelo junto con §e3 sacos de tinta luminosa§r: solo con ella podré revelar lo que rasparon.",
    [("✔ Acepto. Bajaré al Anexo.", 9907, ORO), ("No quiero meterme en los secretos de la Torre.", -1, GRIS)], sound="minecraft:item.book.page_turn",
    avq=[(AFTER, 37), (CANSTART, 42)])
D[9907] = dialog(9907, "Cassian: Lo Que Calla la Torre",
    "§7§o(Te entrega una llave de hierro tan oxidada que parece hueso)§r\n\n" + CAS +
    "Esta llave no existe. Tú no has estado aquí. Y si alguien de la Torre te ve cerca de una fortaleza en ruinas, estabas buscando ojos de Ender, como todos los aventureros sin oficio.\n\n§e§lMisión aceptada:§r Lo Que Calla la Torre",
    [("Entendido.", -1, GRIS)], quest=42, sound="minecraft:block.iron_trapdoor.open", avq=[(CANSTART, 42)])
Qd[42] = quest(42, "Lo Que Calla la Torre I: El Anexo", 2,
    "Cassian te ha enviado a las galerías del Anexo Olvidado, bajo las fortalezas abandonadas. Abate a 10 pececillos de plata y 6 esqueletos.",
    "§7§o(Tras el último esqueleto, un hueco en el muro deja ver un fajo de hojas atado con cordel de archivo. Los cortes son rectos. Nadie arranca así un papel con garras)§r\n\n§3Has encontrado el Registro Arrancado del Anexo.§r Consigue §e3 sacos de tinta luminosa§r y llévaselo todo al Arcano Cassian, en la Torre.",
    [item(0, S, 20), item(1, "minecraft:paper", 1, REGISTRO)], 1000, completion=1, nextq=43, kills=[("Silverfish", 10), ("Skeleton", 6)])
Qd[43] = quest(43, "Lo Que Calla la Torre II: La Tinta Raspada", 0,
    "Lleva al Arcano Cassian, en la Torre, el Registro Arrancado del Anexo y 3 sacos de tinta luminosa.",
    "§7§o(Cassian frota la tinta luminosa sobre las hojas raspadas. Poco a poco reaparecen fechas, números y un nombre que se repite en cada página. Se le hiela el gesto)§r\n\n" + CAS +
    "Xoch. Todas las fechas raspadas coinciden con sus informes de campo. Alguien quería que, si este anexo se abría algún día, el primer nombre que viéramos fuera el suyo.\n\n"
    "Toma tu paga y lo que encontraste ahí abajo. Y quédate mis notas: si a mí me pasa algo, que al menos alguien sepa lo que calla la Torre.",
    [item(0, G, 2), item(1, "minecraft:diamond_leggings", 1, GREBAS), item(2, "minecraft:written_book", 1, LIBRO_ANEXO)], 1600,
    completer="Arcano Cassian", completion=0, items=[item(0, "minecraft:glow_ink_sac", 3), item(1, "minecraft:paper", 1, REGISTRO)], ignore_nbt=0)

# ---------- Tinta Sobre Ceniza ----------
D[9910] = dialog(9910, "Cassian: El Cisma del Registro",
    "§7§o(Compara las hojas recuperadas con los registros de la mesa, con el ceño fruncido y la mirada fija en los trazados)§r\n\n" + CAS +
    "He cruzado los datos del anexo con los informes de los márgenes. Esto no es un simple fallo de contención ni un descuido de Xoch: §calguien ha alterado las lecturas y ha dejado focos activos§r para enturbiar el rastro.\n\n"
    "Si el Gran Canciller cree que fue un error de campo, cerrará filas y castigará donde no debe. Xoch acabará encerrado... o peor, y los márgenes quedarán sin nadie que sepa contenerlos.",
    [("¿Quién querría culpar a Xoch o ensuciar vuestros registros?", 9911, MORADO),
     ("✦ Dime qué hay que eliminar y traer para limpiar ese rastro.", 9912, ORO),
     ("No me interesa meterme en líos internos de la Torre.", -1, GRIS)], sound="minecraft:block.enchantment_table.use", avq=[(AFTER, 43)])
D[9911] = dialog(9911, "Cassian: El sabotaje",
    "§7§o(Habla en voz baja, con frialdad calculada)§r\n\n" + CAS +
    "Quien mueve estos hilos conoce suficiente teoría de la Concordia como para imitar el desgaste de un sello, pero no le importa que el entorno se corrompa mientras dure la confusión.\n\n"
    "Si el desorden se extiende por los márgenes, tanto la Corona como Mildr tendrán excusas para meter las narices donde no les corresponde. Y eso, quizá, es exactamente lo que alguien quiere.",
    [("✦ Entendido. Vamos con los objetivos.", 9912, ORO), ("Lo pensaré antes de actuar.", -1, GRIS)])
D[9912] = dialog(9912, "Cassian: Los focos",
    "§7§o(Marca el sector en su mesa sin perder la compostura)§r\n\n" + CAS +
    "Los focos activos atraen a lo que se alimenta de éter inestable. Rompe su cerco: abate a §e6 endermans§r, §e5 creepers§r y §e5 slimes§r cerca de las zonas donde la piedra suena hueca.\n\n"
    "En uno de los focos encontrarás un §bSello de Contención§r que no debería estar ahí. Tráemelo junto con §e4 fragmentos de amatista§r de las geodas: son cristales que guardan la huella de la distorsión. Sin esas pruebas, no puedo demostrar que hay una mano ajena forzando la falla.",
    [("✔ Acepto. Traeré las pruebas y despejaré la zona.", 9913, ORO), ("Aún no estoy listo.", -1, GRIS)], avq=[(CANSTART, 44)])
D[9913] = dialog(9913, "Cassian: Tinta Sobre Ceniza",
    "§7§o(Cassian moja la pluma y, por primera vez, tacha algo en su propio registro)§r\n\n" + CAS +
    "Si tengo razón, alguien ha escrito con mi letra. Si me equivoco, habré acusado a la Torre de mentirse a sí misma. Cualquiera de las dos cosas me costará el puesto. Ve.\n\n§e§lMisión aceptada:§r Tinta Sobre Ceniza",
    [("Volveré con las pruebas.", -1, GRIS)], quest=44, sound="minecraft:block.respawn_anchor.charge", avq=[(CANSTART, 44)])
Qd[44] = quest(44, "Tinta Sobre Ceniza I: Los Focos", 2,
    "Cassian necesita romper los focos que alimentan la distorsión. Abate a 6 endermans, 5 creepers y 5 slimes.",
    "§7§o(Cuando cae el último, la piedra deja de sonar hueca. Entre la ceniza hay un sello de bronce con el emblema de la Torre... y un glifo que no debería estar ahí, trazado a mano)§r\n\n§3Has encontrado el Sello de Contención Alterado.§r Reúne §e4 fragmentos de amatista§r y llévaselo todo al Arcano Cassian.",
    [item(0, S, 20), item(1, "minecraft:paper", 1, SELLO_ALT)], 1200, completion=1, nextq=45, kills=[("Enderman", 6), ("Creeper", 5), ("Slime", 5)])
Qd[45] = quest(45, "Tinta Sobre Ceniza II: El Sello Alterado", 0,
    "Lleva al Arcano Cassian, en la Torre, el Sello de Contención Alterado y 4 fragmentos de amatista.",
    "§7§o(Guarda las muestras con precisión metódica y te entrega la recompensa sin alardes)§r\n\n" + CAS +
    "Con esto tengo base para revisar los accesos de la Torre y vigilar de cerca los márgenes. Has hecho un trabajo limpio.\n\n"
    "Toma tu paga y este equipo... y mantén la guardia alta. Quien ha sabido colarse en nuestros registros no se detendrá en una sola prueba.",
    [item(0, G, 3), item(1, "minecraft:diamond_chestplate", 1, CORAZA), item(2, "minecraft:written_book", 1, SABOTAJE)], 2200,
    completer="Arcano Cassian", completion=0, items=[item(0, "minecraft:amethyst_shard", 4), item(1, "minecraft:paper", 1, SELLO_ALT)], ignore_nbt=0)

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump({"9170": options([("Sí, quiero registrar mis aptitudes mágicas legalmente.", 9171, AZUL),
    ("¿Qué sucede si un hechicero opera sin vuestra licencia?", 9173, AZUL),
    ("✦ Las lecturas bajo la ciudad...", 9850, ORO),
    ("✦ Asuntos internos de la Torre", 9900, MORADO),
    ("Solo pasaba a saludar. Me retiro.", -1, GRIS)])}, open(O + "/patch.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", list(D), list(Qd))
