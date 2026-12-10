# -*- coding: utf-8 -*-
from gen import *
import json
O = OUT + "/corona"
PL = "§e§lPlácido:§r "
D = {}; Qd = {}
DOC = artefacto("documento_cifrado", "Documento Cifrado", "gold",
    ["Lacre negro sin escudo.", "Escrito en una clave que no es de la Cancillería.", "Llévalo a Plácido, en Palacio."])
DESPACHO = book("Despacho Reservado", "Plácido", [
    P(H("DESPACHO\nRESERVADO DE\nCANCILLERÍA", "gold"), I("De Plácido, Cortesano de la Cámara Real.\nPara los ojos de Su Majestad. Y de nadie más.")),
    P(C("Majestad:\n\n", "gold", True), "Los asaltantes de los caminos no eran simples bandidos. Llevaban ballestas nuevas, sin marca de armero, y raciones de un mismo almacén. ", C("Alguien los abastece.", "dark_red")),
    P("El documento cifrado que llevaban no usa la clave de la Cancillería ni la de los gremios. Usa una clave antigua, de las que solo se enseñaban en ", C("archivos que ya no existen", "dark_red"), "."),
    P("No acuso a nadie, Majestad. Pero observo: cada vez que los caminos se vuelven inseguros, la Catedral predica que solo la fe protege, y la Torre insinúa que solo su vigilancia basta."),
    P("Y cada vez, ", C("la Corona parece un poco más pequeña", "dark_red", True), ". El miedo no es un accidente en Valdoria. Es una moneda. Y alguien la está acuñando."),
    P("Recomiendo calma en público y bolsas llenas en los puestos clave. Migi organizará una ceremonia para recordar al pueblo quién vela por él.\n\n", C("Vuestro siempre leal,\nPlácido", "gold", True)),
], "Despacho Reservado de Cancillería", "gold", ["Para los ojos de Su Majestad.", "Sellado con lacre de la Cancillería."])
NOTAS = book("Notas de Cancillería", "Cancillería Real", [
    P(H("NOTAS DE\nCANCILLERÍA", "gold"), C("Sobre el Equilibrio de la Corona\n\n", "gold", True), I("Archivo de la Cámara Real")),
    P("Gobernar Valdoria no consiste en dictar leyes desde un estrado, sino en mantener ", C("tres navajas en el aire", "dark_red"), " sin que ninguna corte el cuello del rey."),
    P("El Emperador ", C("Aldric Valtherion", "gold"), " entiende que la Corona es el único eje capaz de impedir que la ciudad se parta en dos:"),
    P("por un lado, la rigidez moral y el peso social de la ", C("Catedral", "dark_red"), "; por otro, el orgullo calculador y los secretos de ", C("La Alta Concordia", "dark_aqua"), "."),
    P("Cuando la tensión sube en las calles, los primeros en temblar son los mercaderes y los recaudadores."),
    P("Si el miedo se instala en los barrios o en los caminos, las rutas se encarecen, los gremios murmuran y cada facción intenta cobrar un precio distinto a cambio de su ", C("«lealtad»", "dark_red"), "."),
    P("Para palacio, ", C("una ciudad asustada es una ciudad ingobernable.", "gold", True)),
], "Notas de Cancillería — Sobre el Equilibrio de la Corona", "gold", ["Archivo de la Cámara Real.", "Sobre las tres navajas de Valdoria."])
ARTE = book("El Arte de Sostener el Trono", "Anónimo de la corte", [
    P(H("SOBRE EL ARTE\nDE SOSTENER\nEL TRONO", "gold"), I("Atribuido a un consejero de la corte.\nSin firma.")),
    P("Una corona no se defiende únicamente con lanzas en las puertas; se defiende con ", C("calma en el rostro", "gold"), ", ", C("bolsas llenas en los puestos clave", "gold"), " y ", C("ojos atentos donde nadie cree que miran", "gold"), "."),
    P("Si los súbditos dudan de la ley, la ", C("Catedral", "dark_red"), " ofrecerá dogmas; si dudan del mañana, ", C("La Alta Concordia", "dark_aqua"), " ofrecerá secretos."),
    P("La tarea de la Corona es que sigan necesitando ", C("el orden", "gold", True), " por encima de todo."),
], "Sobre el Arte de Sostener el Trono", "gold", ["Sin firma.", "Atribuido a un consejero de la corte."])
MANZANA = '{ %s }' % nbt_display("Manzana de la Mesa Imperial", "gold", ["Servida solo en la mesa de Su Majestad.", "Cortesía de la Cancillería."], True)

D[9940] = dialog(9940, "Plácido: Los asuntos de la Corona",
    "§7§o(Plácido despide a un paje con un gesto y cierra el libro de cuentas)§r\n\n" + PL +
    "En palacio todo es asunto de la Corona, querido amigo. Lo difícil es saber cuál conviene tratar en voz alta... y cuál en esta habitación.",
    [("¿Qué se dice en palacio de los temblores?", 9845, MORADO),
     ("✦ ¿Qué opina el Emperador de todo esto?", 9846, ROJO),
     ("✦ Los caminos y los murmullos", 9941, ORO),
     ("« Volver", 9610, GRIS), ("Con permiso.", -1, GRIS)], sound="minecraft:item.book.page_turn")
D[9941] = dialog(9941, "Plácido: Monedas y murmullos",
    "§7§o(Dobla un pergamino con parsimonia mientras te observa con una sonrisa breve y medida, sin rastro de calidez)§r\n\n" + PL +
    "Las murallas parecen tranquilas desde los balcones de palacio, pero en los pasillos ya se oye el eco de lo que pasa fuera. Cuando los caminos se vuelven inseguros y los rumores corren más deprisa que los mensajeros, el trono pierde margen.\n\n"
    "El Emperador quiere orden. Migi quiere una ceremonia que lo disimule. Yo quiero §epruebas§r antes de que el escándalo nos obligue a reaccionar tarde.",
    [("¿Qué está ocurriendo exactamente en esos caminos?", 9942, MORADO),
     ("✦ Dime qué hay que limpiar y traer para palacio.", 9943, ORO),
     ("Las intrigas de palacio no van conmigo.", -1, GRIS)], avq=[(CANSTART, 48)])
D[9942] = dialog(9942, "Plácido: El juego de la corte",
    "§7§o(Baja la voz apenas un tono, manteniendo un aire elegante y afilado)§r\n\n" + PL +
    "En Valdoria nadie hace un movimiento gratis. Unos predican, otros calculan en su torre y otros intentan pescar en río revuelto mientras la gente mira hacia otro lado.\n\n"
    "Las caravanas que abastecen la ciudad están siendo asaltadas por partidas de §cbandidos con ballestas nuevas§r. Bandidos no compran ballestas nuevas, amigo mío. Alguien se las da. Si dejamos que la inestabilidad crezca, todos querrán cobrar factura a la Corona.",
    [("✦ Tiene sentido. Vamos con los objetivos.", 9943, ORO), ("Lo tendré en cuenta.", -1, GRIS)])
D[9943] = dialog(9943, "Plácido: Los objetivos",
    "§7§o(Señala un punto en el mapa con gesto preciso)§r\n\n" + PL +
    "Recorre los caminos y los puestos de vigía abandonados. Abate a §e10 saqueadores§r y a §e4 zombis§r que rondan las rutas, y busca entre los asaltantes un §6Documento Cifrado§r. Tráemelo junto con §e3 ballestas§r suyas: quiero ver de qué armero salieron.\n\n"
    "Hazlo con discreción; lo que no se sepa hasta que esté resuelto es más fácil de gobernar.",
    [("✔ Acepto el encargo. Traeré el documento y las armas.", 9944, ORO), ("Aún no estoy listo para salir.", -1, GRIS)], avq=[(CANSTART, 48)])
D[9944] = dialog(9944, "Plácido: Monedas y Murmullos en la Sombra",
    "§7§o(Te desliza una bolsa pequeña de monedas por encima de la mesa sin mirarla)§r\n\n" + PL +
    "Para gastos del camino. Y para que, si alguien te pregunta, digas que trabajas para un mercader de telas. Nadie investiga a un mercader de telas.\n\n§e§lMisión aceptada:§r Monedas y Murmullos en la Sombra",
    [("Un mercader de telas. Entendido.", -1, GRIS)], quest=48, sound="minecraft:entity.villager.trade", avq=[(CANSTART, 48)])
Qd[48] = quest(48, "Monedas y Murmullos I: Los Caminos", 2,
    "Plácido necesita despejar las rutas de suministro. Abate a 10 saqueadores y 4 zombis en los caminos y alrededores de Valdoria.",
    "§7§o(Entre las pertenencias del último asaltante hay un pliego lacrado en negro, sin escudo. La escritura no se parece a ninguna que conozcas)§r\n\n§6Has encontrado el Documento Cifrado.§r Reúne §e3 ballestas§r de los asaltantes y llévaselo todo a Plácido, en Palacio.",
    [item(0, S, 15), item(1, "minecraft:paper", 1, DOC)], 900, completion=1, nextq=49, kills=[("Pillager", 10), ("Zombie", 4)])
Qd[49] = quest(49, "Monedas y Murmullos II: Las Pruebas", 0,
    "Lleva a Plácido, en Palacio, el Documento Cifrado y 3 ballestas de los asaltantes.",
    "§7§o(Examina el documento y las ballestas con gesto satisfecho y frío. Pasa el pulgar por la culata de una: no tiene marca de armero)§r\n\n" + PL +
    "Excelente. Con esto tenemos un hilo del que tirar sin levantar pánico innecesario en la corte. Ballestas nuevas, sin marca, y una clave que no usa nadie desde hace generaciones...\n\n"
    "Toma tu recompensa y este despacho: es una copia del que llevaré a Su Majestad. Recuerda: en palacio, la información bien guardada vale más que una espada desenvainada.",
    [item(0, G, 2), item(1, "minecraft:golden_apple", 3, MANZANA), item(2, "minecraft:written_book", 1, DESPACHO)], 1300,
    completer="Plácido", completion=0, items=[item(0, "minecraft:crossbow", 3), item(1, "minecraft:paper", 1, DOC)], ignore_nbt=0)
for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump({"9610": options([("✦ La discreción tiene un precio, Plácido...", 9611, ORO),
    ("¿Cómo están realmente las cosas en la corte?", 9613, BLANCO),
    ("✦ Plácido, una palabra discreta...", 9616, ORO),
    ("✦ Los asuntos de la Corona", 9940, ROJO),
    ("No me meto en intrigas de nobles. Con permiso.", -1, GRIS)])}, open(O + "/patch.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({"notas": NOTAS, "arte": ARTE}, open(O + "/libros.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
