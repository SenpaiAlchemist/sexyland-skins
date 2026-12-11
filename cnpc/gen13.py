# -*- coding: utf-8 -*-
# Gremio de Aventureros: dialogos de Edergart y Cynan + libro "Como funciona el Gremio"
from gen import *
import json, os
O = OUT + "/gremio"; os.makedirs(O + "/dialogs", exist_ok=True)
ED = "§a§lEdergart:§r "
CY = "§6§lCynan:§r "
D = {}

D[9970] = dialog(9970, "Edergart: Cómo funciona el Gremio",
    "§7§o(Edergart cierra el libro de registros y lo empuja a un lado, como quien va a explicar algo que ha repetido mil veces... y aún le gusta explicar)§r\n\n" + ED +
    "En Valdoria, los señores discuten sobre el trono, los sacerdotes vigilan las almas y los arcanos miden el éter. §aEl Gremio existe para lo demás.§r\n\n"
    "Para el trabajo sucio, los caminos abiertos, los encargos de campo y la supervivencia de quienes se ganan la vida fuera de los muros seguros.\n\n"
    "Aquí encontrarás encargos regulares, rutas de trabajo, licencias y un rango que respalde tu nombre. Y algo que vale más que el oro: §aun lugar neutral§r cuando las grandes casas chocan entre sí.",
    [("¿Y cuál es vuestro papel, Edergart?", 9971, VERDE),
     ("¿Neutral? ¿No servís al Imperio?", 9972, ORO),
     ("📖 ¿Tenéis algo por escrito para leerlo con calma?", 9973, AZUL),
     ("Entendido. Volvamos a lo mío.", 9330, GRIS)],
    sound="minecraft:item.book.page_turn")

D[9971] = dialog(9971, "Edergart: El mostrador",
    "§7§o(Golpea el mostrador con los nudillos, dos veces, con cariño)§r\n\n" + ED +
    "Yo llevo el orden de este mostrador: licencias, registros de contratos y condiciones de cada trabajo. Soy quien mide si un encargo compensa... y quien tramita el avance de cada aventurero.\n\n"
    "Pero no te equivoques: yo no decido quién vale. §aEso lo decide el campo.§r Para eso está §6Cynan§r. Él ha sobrevivido a rutas que a otros se tragaron, y sabe distinguir a un aventurero de un imprudente con solo mirarle las botas.\n\n"
    "Y por encima de los dos, el §6Gran Maestre§r. Los rangos que de verdad pesan salen de su mesa, no de la mía.",
    [("¿Neutral? ¿No servís al Imperio?", 9972, ORO),
     ("Volver", 9970, GRIS)])

D[9972] = dialog(9972, "Edergart: La espada y el escudo",
    "§7§o(Se quita las lentes y las limpia con calma antes de responder)§r\n\n" + ED +
    "Servimos al Imperio, sí. §6El Gremio es la espada y el escudo del Imperio§r: la espada que va donde los soldados de la Corona no llegan, y el escudo que se pone delante de quien no puede defenderse.\n\n"
    "Pero servimos al Imperio, §ano a sus casas§r. No tomamos partido en las intrigas de palacio, ni en el dogma de la Catedral, ni en los cálculos de La Alta Concordia.\n\n"
    "Y por eso mismo, cuando algo empieza a torcerse en los caminos (los recursos que faltan, las rutas que se cierran, las primeras señales de inestabilidad), nos enteramos antes que nadie. Mucho antes de que estalle en la capital.\n\n"
    "§7Y recuerda: el Gremio no es una competencia. Los rangos no son trofeos; son responsabilidades.",
    [("¿Y cuál es vuestro papel, Edergart?", 9971, VERDE),
     ("Volver", 9970, GRIS)])

D[9974] = dialog(9974, "Cynan: Lo que es el Gremio",
    "§7§o(Cynan se apoya en el pilar, con los brazos cruzados y una cicatriz nueva en la ceja)§r\n\n" + CY +
    "¿El Gremio? Edergart te dirá que es licencias y contratos. Y tiene razón: sin papeles, esto sería una banda de mercenarios.\n\n"
    "Pero yo te diré lo que es ahí fuera: §6es saber que alguien volverá a buscarte si no regresas.§r\n\n"
    "Mi trabajo es filtrar. He visto a muchos confundir la aventura con la imprudencia. Esos no duran. El buen aventurero no es el que más corre hacia el peligro... §6es el que vuelve para contarlo y avisar a los demás.",
    [("¿Qué has visto últimamente en los caminos?", 9975, ORO),
     ("Volver", 9550, GRIS)],
    sound="minecraft:item.armor.equip_chain")

D[9975] = dialog(9975, "Cynan: Señales en los caminos",
    "§7§o(Baja la voz y mira hacia la puerta)§r\n\n" + CY +
    "Cosas pequeñas. Del tipo que nadie en palacio mira.\n\n"
    "Caravanas que llegan con la mitad de carga. Aldeas que de repente piden escolta para ir al pozo. Bestias que bajan de las montañas en épocas que no les tocan. Y algún camino que antes era seguro y ahora huele a ceniza.\n\n"
    "Los señores discuten en la capital. Los sacerdotes rezan. Los de la Torre miden. Pero §6los primeros que ven cuando algo se rompe somos nosotros§r, en los caminos.\n\n"
    "Si coges encargos del Gremio, abre bien los ojos. Lo que encuentres ahí fuera puede valer más que la recompensa.",
    [("Lo tendré en cuenta, Cynan.", -1, GRIS)])

GREMIO = book("Cómo funciona el Gremio", "Edergart, Secretario del Gremio", [
    P(H("CÓMO FUNCIONA\nEL GREMIO DE\nAVENTUREROS", "dark_green"), I("Para quien prefiere entender antes de firmar.\n— Edergart, Secretario")),
    P(C("Lo que somos\n\n", "dark_green", True), "En Valdoria, los señores discuten sobre el trono, los sacerdotes vigilan las almas y los arcanos miden el éter. ", C("El Gremio existe para lo demás.", "dark_green", True)),
    P("Nuestro terreno es el ", C("trabajo sucio", "dark_red"), ", los ", C("caminos abiertos", "dark_green"), ", los encargos de campo y la supervivencia práctica de quienes se ganan la vida fuera de los muros seguros."),
    P(C("Lo que no somos\n\n", "dark_green", True), "No tomamos partido en las intrigas de palacio, ni en el dogma de la ", C("Catedral", "dark_red"), ", ni en los cálculos de ", C("La Alta Concordia", "dark_aqua"), ".\n\nServimos al Imperio, ", C("no a sus casas", "gold", True), "."),
    P(C("La espada y el escudo\n\n", "gold", True), "El Gremio es la ", C("espada", "gold"), " que va donde los soldados de la Corona no llegan, y el ", C("escudo", "gold"), " que se pone delante de quien no puede defenderse."),
    P(C("Lo que ofrecemos\n\n", "dark_green", True), "• Encargos regulares.\n• Rutas de trabajo.\n• Licencias y rangos que respaldan tu nombre.\n• Un punto de apoyo ", C("neutral", "dark_green", True), " cuando las grandes casas chocan."),
    P(C("Edergart\n", "dark_green", True), I("Secretario\n\n"), "Lleva el mostrador: licencias, registros de contratos y condiciones de cada trabajo. Mide si un encargo compensa y tramita el avance de cada aventurero."),
    P(C("Cynan\n", "gold", True), I("Veterano\n\n"), "Aporta la experiencia de campo y el criterio de quien ha sobrevivido a rutas duras. Es el filtro real frente a quienes confunden la aventura con la imprudencia."),
    P(C("El Gran Maestre\n\n", "dark_purple", True), "Los rangos que de verdad pesan salen de su mesa. Quien aspire a más que una licencia deberá ganarse su atención... y una carta con su sello."),
    P(C("Una advertencia\n\n", "dark_red", True), "El Gremio ", C("no es una competencia", "dark_red", True), ". Los rangos no son trofeos: son responsabilidades.\n\n", I("Un aventurero que solo piensa en subir es una espada sin empuñadura.")),
    P(C("Los ojos del reino\n\n", "dark_green", True), "Los primeros en ver cuando algo se rompe en los caminos (recursos que faltan, rutas que se cierran, bestias fuera de época) somos nosotros. ", C("Mucho antes de que estalle en la capital.", "dark_red")),
], "Cómo funciona el Gremio", "dark_green", ["Por Edergart, Secretario del Gremio.", "Para quien prefiere entender antes de firmar."])

D[9973] = dialog(9973, "Edergart: El folleto del Gremio",
    "§7§o(Saca de debajo del mostrador un pequeño libro encuadernado en verde)§r\n\n" + ED +
    "Este es «§aCómo funciona el Gremio§r». Léelo con calma; está escrito para gente que prefiere entender antes de firmar. Cosa rara, por cierto.\n\n"
    "Llévate una copia, es gratis. Las imprimo yo mismo, así que no la uses para calzar mesas.",
    [("📖 Tomar una copia", -1, AZUL, "give @dp minecraft:written_book" + GREMIO + " 1"),
     ("Volver", 9970, GRIS)])

D[9973] = D[9973].replace('"OptionType": 0, "Title": "📖 Tomar una copia"', '"OptionType": 4, "Title": "📖 Tomar una copia"')

for k, v in D.items():
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
json.dump({"gremio": GREMIO}, open(O + "/libro_gremio.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", list(D))
