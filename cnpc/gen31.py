# -*- coding: utf-8 -*-
# Archivo Prohibido - Volumen I (Edergart). Solo para quien tenga sl_archivo >= 1 (SirCalus).
# Dialogos 10320-10323, quests 120-121
from gen import *
from cnpcfmt import fmt
import os
O = OUT + "/archivo1"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Qd = {}
def acc(t): return "§7§o(" + t + ")§r\n\n"
ED = "§6§lEdergart:§r "
def campeon(dtxt, tipo, val):
    # segundo marcador: sl_rango (tipo 2 BIGGER / 0 SMALLER)
    return dtxt.replace('"AvailabilityScoreboard2Objective": "", "AvailabilityScoreboard2Type": 0, "AvailabilityScoreboard2Value": 0',
                        '"AvailabilityScoreboard2Objective": "sl_rango", "AvailabilityScoreboard2Type": %d, "AvailabilityScoreboard2Value": %d' % (tipo, val), 1)
def solo_archivo(dtxt):
    return dtxt.replace('"AvailabilityScoreboardObjective": "", "AvailabilityScoreboardType": 0, "AvailabilityScoreboardValue": 0',
                        '"AvailabilityScoreboardObjective": "sl_archivo", "AvailabilityScoreboardType": 2, "AvailabilityScoreboardValue": 0', 1)

VOL1 = book("Archivo Prohibido - Volumen I", "Óculo, el Archivista", [
    P(H("ARCHIVO\nPROHIBIDO\n\nVolumen I", "dark_purple"), I("De la Asamblea que medía el cielo.\n\nHoja arrancada de un libro mayor. Los bordes están quemados.")),
    P("Antes de los templos y antes de las coronas, el mundo no tenía dueño: tenía ", C("medida", "dark_purple", True), ".\n\nLa medían ellos. Muchos, y con una sola voz. Se sentaban sobre el cielo y anotaban el peso de cada cosa."),
    P("Yo era sus ojos. Yo escribía.\n\nCada río, cada montaña, cada nombre de cada hombre nacido en Eldoria pasó por mi pluma. ", C("Nada se movía sin quedar anotado.", "dark_red")),
    P(C("Los caminos\n\n", "dark_aqua", True), "Los caminos de Eldoria no los trazaron los hombres. Los trazamos nosotros, como las líneas de un libro de cuentas. Por ellos corre el éter igual que la tinta por el papel."),
    P("Por eso quien recorre los caminos ", C("aprende sin saberlo", "dark_aqua"), ". Por eso los que viven de ellos, los del barro y los contratos, oyen cosas que los sabios de la Torre nunca oirán."),
    P(C("La primera grieta\n\n", "dark_red", True), "Un día, uno de nosotros quiso medir algo que no debía medirse: ", C("la voluntad de los hombres", "dark_red", True), ".\n\nOtro se opuso. Y por primera vez, la voz única se oyó con dos tonos."),
    P(I("Aquí la hoja se rompe.\n\nEn el margen, con otra letra más reciente, alguien ha escrito:\n\n"), C("«Las demás hojas no están perdidas. Están repartidas. Busca la piedra que reza.»", "dark_purple", True)),
], "Archivo Prohibido - Volumen I", "dark_purple", ["De la Asamblea que medía el cielo.", "Hoja arrancada de un libro mayor."])

# ---- Dialogos ----
D[10320] = solo_archivo(dialog(10320, "Edergart: La hoja del Archivo",
    acc("Deja la pluma muy despacio. Mira a los lados del mostrador antes de contestar, y baja la voz") + ED +
    "¿Quién te ha hablado de eso? No. No me lo digas. Si lo sabes, es porque alguien quiso que lo supieras, y prefiero no saber quién.\n\n"
    "Sí. El Gremio guarda una hoja. La heredé de mi predecesor junto con el registro, y él de la suya. Nadie la ha leído entera. "
    "§7Yo tampoco... o eso le digo a todo el mundo.§r\n\n"
    "No se la doy a cualquiera que pregunte. Solo a un §6§lCampeón del Gremio§r, y aun así tendrá que ganársela.\n\n§8[Requiere rango: §eCampeón del Gremio§8]§r",
    [("⚔ Decidme qué tengo que hacer.", 10321, VERDE),
     ("⚔ Decidme qué tengo que hacer.", 10323, GRIS),
     ("¿Por qué la guarda el Gremio?", 10322, AZUL),
     ("Volver", 9330, GRIS)], sound="minecraft:block.chest.locked"))
D[10322] = solo_archivo(dialog(10322, "Edergart: Por qué el Gremio",
    acc("Se encoge de hombros, pero no sonríe") + ED +
    "Porque nadie sospecha de un secretario. La Catedral busca herejes, la Torre busca magos sin licencia y la Corona busca traidores. "
    "Nadie busca papeles viejos debajo de un registro de contratos.\n\n"
    "§7Y porque quien me la dio me hizo jurar que solo la entregaría a alguien que no la quisiera para sí mismo. Demuéstrame que eres ese alguien.",
    [("Entendido. ¿Qué debo hacer?", 10321, VERDE), ("Volver", 10320, GRIS)]))
D[10321] = campeon(solo_archivo(dialog(10321, "Edergart: Los que asaltan los caminos",
    acc("Saca un contrato sin sello y lo desliza bajo tu mano, sin soltarlo del todo") + ED +
    "Los caminos del norte están llenos de asaltantes con ballestas sin marca de herrero. Cynan cree que alguien los arma. Yo sé que tiene razón.\n\n"
    "Abate a §e12 saqueadores§r y §e4 vindicadores§r. Después tráeme §e4 ballestas§r de las suyas y §e2 estandartes§r de sus capitanes, "
    "para que pueda comprobar de dónde salen. Y §e1 moneda de oro§r: el Gremio no regala ni sus secretos.\n\n"
    "Cuando vuelvas, la hoja será tuya. §7Y nunca me la viste dar.§r\n\n§e§lMisión aceptada:§r El Precio del Plomo",
    [("Volveré con las pruebas.", -1, VERDE)], quest=120, sound="minecraft:item.book.page_turn", avq=[(CANSTART, 120)])), 2, 9)
D[10323] = campeon(solo_archivo(dialog(10323, "Edergart: Aún no",
    acc("Niega con la cabeza y vuelve a coger la pluma") + ED +
    "Todavía no. Esa hoja solo la recibe un §6§lCampeón del Gremio§r. Es el rango más alto que este mostrador puede dar, y no pienso saltarme la regla ni por ti.\n\n"
    "§7Sube de rango. Cumple contratos. Supera las pruebas de Guts, Meliodas y Gojō. Cuando lleves el título de Campeón, vuelve y hablaremos.",
    [("Volveré cuando sea Campeón.", -1, GRIS), ("Volver", 9330, GRIS)])), 0, 10)

# ---- Misiones ----
Qd[120] = quest(120, "El Precio del Plomo I: Los asaltantes del norte", 2,
    "Abate a 12 saqueadores y 4 vindicadores en los caminos de Eldoria.",
    "§7§o(El último asaltante cae. Entre sus cosas hay una ballesta sin marca y un sello de cera con tres muescas)§r\n\n"
    "§6Asaltantes abatidos.§r Lleva a §6Edergart§r, en el Gremio, §e4 ballestas§r, §e2 estandartes de saqueador§r y §e1 moneda de oro§r.",
    [], 800, completion=1, nextq=121, kills=[("Pillager", 12), ("Vindicator", 4)])
Qd[121] = quest(121, "El Precio del Plomo II: Las pruebas", 0,
    "Entrega a Edergart, en el Gremio de Aventureros, 4 ballestas, 2 estandartes de saqueador (estandarte ominoso) y 1 moneda de oro.",
    acc("Edergart examina las ballestas una a una. Asiente. Abre un cajón con doble fondo, saca una hoja doblada con bordes quemados y la pone en tus manos sin mirarla") + ED +
    "Ni una palabra. Ni a Cynan, ni al Gran Maestre, ni a nadie.\n\n"
    "§7Y si alguien te pregunta, este libro lo encontraste en el barro.§r\n\n"
    "§5✦ Has recibido: Archivo Prohibido - Volumen I.",
    [item(0, "minecraft:written_book", 1, VOL1)], 1500, completer="Edergart", completion=0,
    items=[item(0, "minecraft:crossbow", 4), item(1, "minecraft:white_banner", 2), item(2, G, 1)], ignore_nbt=1)

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
Qd[121] = Qd[121].replace('"IgnoreDamage": 0b', '"IgnoreDamage": 1b')
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
print("ok", sorted(D), sorted(Qd))
