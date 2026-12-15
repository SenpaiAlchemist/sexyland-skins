# -*- coding: utf-8 -*-
# Libros secretos escondidos en el Gremio de Aventureros (4)
from gen import *
import os, json
O = OUT + "/libros_secretos"; os.makedirs(O, exist_ok=True)

L1 = book("Cuentas que no se cuentan", "Sin firma", [
    P(H("CUENTAS QUE\nNO SE CUENTAN", "dark_gray"), I("Cuaderno de tapas negras.\nLetra pequeña y apretada, la misma de los registros oficiales.")),
    P("Lo que va en el tablón es para los que firman. Lo que va aquí es para el que tenga que sustituirme.\n\nSi lees esto y no eres esa persona, ", C("cierra el cuaderno", "dark_red", True), "."),
    P(C("La Cláusula Gris\n\n", "dark_gray", True), "Todo contrato del camino viejo del norte lleva una línea que nadie lee: si el aventurero no vuelve en doce días, ", C("se le da por desertor", "dark_red"), ", no por muerto."),
    P("Un desertor no deja viuda con derecho a cobro. Un desertor no obliga al Gremio a mandar a nadie a buscarlo.\n\n", I("Tres en el último invierno. Los tres llevaban el sello de la Cancillería en el contrato.")),
    P(C("El acuerdo con la Cancillería\n\n", "dark_purple", True), "Cada luna, una copia del registro de salidas viaja a palacio: quién cruza los muros, cuándo y hacia dónde."),
    P("A cambio, nadie de la Corona baja a las Arcas ni pregunta por lo que guardamos en ellas.\n\nEl Gremio es neutral. ", C("Neutral no significa ciego", "dark_red"), ". Significa que todos creen que vemos lo mismo que ellos."),
    P(C("Para mi sucesor\n\n", "dark_aqua", True), "No borres la Cláusula. No hables del acuerdo con Cynan: él cree que los desertores existen.\n\nY si un día la copia del registro vuelve de palacio ", C("con nombres tachados", "dark_red", True), ", no preguntes quién los tachó."),
], "Cuentas que no se cuentan", "dark_gray", ["Cuaderno de tapas negras, sin firma.", "Escondido en el doble fondo del escritorio de registros."])

L2 = book("Sobre el hombre del trono", "C.", [
    P(H("SOBRE EL\nHOMBRE DEL\nTRONO", "gold"), I("Carta sin enviar.\nEl lacre está roto y vuelto a pegar.")),
    P("Me pediste que te dijera qué clase de hombre es Aldric Valtherion. No es cruel. Es peor: ", C("es paciente", "dark_red", True), ".\n\nNo castiga cuando se le ofende. Castiga cuando le conviene que se sepa."),
    P("Lo que teme no es una espada. Teme ", C("la duda", "gold", True), ". Un reino puede perder una batalla y seguir siendo reino. Lo que no sobrevive es que la gente se pregunte, en voz alta, si el trono aún manda."),
    P(C("Plácido\n\n", "dark_purple", True), "Es la mano que entra en las casas sin abrir la puerta. Sabe quién debe, quién ama a quién y quién habla de más en las tabernas.\n\nAldric no le pregunta cómo lo sabe. Esa es la regla."),
    P(C("Migi\n\n", "light_purple", True), "Cuando algo sale mal, Migi organiza una ceremonia. Estandartes nuevos, un desfile, una misa. El pueblo mira los colores y ", C("olvida las preguntas", "dark_red"), ".\n\nNo es vanidad. Es estrategia."),
    P("Si alguna vez te llaman a la sala del trono sin motivo, no es una audiencia. ", C("Es una medida", "dark_red", True), ": quieren ver cuánto pesas.\n\nInclina la cabeza. Pero no tanto que no puedas ver quién está detrás de las cortinas."),
    P(I("Quema esta carta cuando la leas.\n\n— C.\n\n"), C("(Nadie la quemó.)", "dark_gray")),
], "Sobre el hombre del trono", "gold", ["Carta sin enviar, firmada «C.».", "Oculta tras el atril apartado del salón."])

L3 = book("Lo que trajimos del camino", "Cynan", [
    P(H("LO QUE\nTRAJIMOS\nDEL CAMINO", "dark_green"), I("Notas de campo de Cynan.\nManchadas de barro y de algo que no es barro.")),
    P("Los asaltantes del cruce no eran bandidos. Los bandidos roban comida, botas, monedas. ", C("Estos solo buscaban una caja", "dark_red", True), ". Y la dejaron en el suelo cuando vieron que no era la que querían."),
    P(C("Las ballestas\n\n", "dark_gray", True), "Seis. Ni una sola marca de herrero. Madera curada, cuerda nueva, la grasa de los mecanismos todavía blanda.\n\nUn arma así no se fabrica en un taller de camino. ", C("Se fabrica en un arsenal", "dark_red"), "."),
    P(C("La clave antigua\n\n", "gold", True), "El encargo llegó por un intermediario: «recuperar un objeto de valor histórico, sin preguntas». Pagaban el triple.\n\nEl objeto apestaba a azufre. Las huellas del que la perdió acababan junto a un portal apagado."),
    P("Edergart lo archivó como «contrato privado». Pero el sello de cera del intermediario tenía ", C("las mismas tres muescas", "dark_purple", True), " que los sobres que bajan de la Cancillería."),
    P(C("Lo que pienso\n\n", "dark_green", True), "Alguien en palacio arma a los que asaltan los caminos. Y luego nos paga a nosotros para limpiar lo que se les cae.\n\nDos veces cobra la Corona. ", C("Dos veces sangramos nosotros", "dark_red"), "."),
    P(I("No lo he dicho en voz alta. Si este cuaderno aparece y yo no, ya sabéis por qué.\n\n— Cynan")),
], "Lo que trajimos del camino", "dark_green", ["Notas de campo de Cynan, el veterano.", "Escondidas en la bodega, tras los barriles de la trastienda."])

L4 = book("Cuaderno del barro", "Anónimo", [
    P(H("CUADERNO\nDEL BARRO", "dark_aqua"), I("Hojas sueltas atadas con cordel.\nNo hay nombre. Sí hay fechas, y todas son de noche.")),
    P("Llevo veinte años en los caminos. Sé cuándo un bosque está callado porque hay lobos y cuándo está callado porque ", C("algo lo escucha", "dark_purple", True), "."),
    P(C("Señales\n\n", "dark_aqua", True), "• Hay brújulas que giran solas cerca de los mojones del norte.\n• El agua bendita de la Catedral ", C("sisea", "dark_red"), " al tocar ciertas piedras.\n• Bajo la plaza, de madrugada, el suelo vibra como una cuerda tensa."),
    P(C("La Torre\n\n", "dark_purple", True), "En Valyria dicen que lo contienen. Pero sus registros cambian de una semana a otra, y el anexo que sellaron hace treinta y un años ", C("tiene la cerradura por fuera", "dark_red"), ".\n\nQuien sella algo así no teme que entren. Teme que salga."),
    P(C("El ojo\n\n", "dark_gray", True), "En tres mojones he visto grabado un ojo sin párpado. El que todo lo ve, dicen los del Archivo.\n\nEn el cuarto, alguien lo había rayado de lado a lado con un cuchillo. ", C("Como si lo hubieran cegado", "dark_red", True), "."),
    P("No sé si son los mismos. No sé si son enemigos. Solo sé que unos vigilan y otros ", C("no quieren ser vistos", "dark_purple"), ".\n\nY que los dos han estado en nuestros caminos antes que nosotros."),
    P(I("Si encuentras esto, no lo lleves a la Catedral ni a la Torre. Léelo, apréndetelo y vuelve a dejarlo donde estaba.\n\nAlguien más tendrá que encontrarlo.")),
], "Cuaderno del barro", "dark_aqua", ["Hojas sueltas atadas con cordel.", "Ocultas en lo alto de una viga del Gremio."])

cmds = []
for b in (L1, L2, L3, L4):
    cmds.append("give SenpaiAlchemist minecraft:written_book" + b + " 1")
json.dump(cmds, open(O + "/give.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", [len(c) for c in cmds])
