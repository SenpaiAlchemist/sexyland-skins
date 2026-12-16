# -*- coding: utf-8 -*-
# Mision de Van Hohenheim: "El Umbral entre Mundos" (quests 117-119, dialogos 10304, 10306-10312)
# Premio final (Vaelen Thorne): aprende Portal y Pocket Dimension + pergaminos (function sexyland:hohenheim_premio)
from gen import *
from cnpcfmt import fmt
import os
O = OUT + "/umbral"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Qd = {}
def acc(t): return "§7§o(" + t + ")§r\n\n"
VH = "§6§lHohenheim:§r "
TH = "§5§lGran Canciller Vaelen:§r "
ROOT = 10300
CARTA = '{ %s }' % nbt_display("Carta sellada de Van Hohenheim", "gold",
    ["Lacrada con un círculo de transmutación rojo.", "Dirigida al Gran Canciller Vaelen Thorne."], True)

D[10304] = dialog(10304, "Van Hohenheim: Encargos",
    acc("Cierra el cuaderno de diagramas y te mira por encima de las gafas") + VH +
    "Estoy cartografiando las corrientes bajo Valdoria. Si en alguna mazmorra ves §cpiedras rojas que laten§r o círculos tallados en el suelo, no los toques: ven a decírmelo.\n\n"
    "§7Aunque quizá no hayas venido a por eso. Tienes la mirada de quien quiere aprender algo que no debería.",
    [("⚗ Enseñadme a abrir umbrales entre lugares.", 10306, ORO),
     ("✦ ¿Qué hago ahora con la carta?", 10309, AZUL),
     ("✦ Los umbrales ya obedecen a mi voluntad.", 10312, VERDE),
     ("Volver", ROOT, GRIS)])

D[10306] = dialog(10306, "Van Hohenheim: El arte del umbral",
    acc("Se quita las gafas y las limpia despacio, como si ganara tiempo") + VH +
    "Hay dos artes que aprendí en Xerxes antes de que Xerxes dejara de existir. La primera, §5el Portal§r: doblar el mundo como una hoja de papel y unir dos puntos lejanos. "
    "La segunda, §5la Dimensión de Bolsillo§r: abrir un pliegue entre los mundos donde nada ni nadie puede seguirte.\n\n"
    "Te las enseñaré. Pero la alquimia exige un intercambio equivalente: §cmateria del vacío, el eco de los que caminan entre mundos, y el sello del Canciller.§r\n\n"
    "§7No es una lección. Es un precio. Y es alto.",
    [("✦ Acepto. Pagaré el precio.", 10307, VERDE),
     ("¿Por qué necesitáis el sello de Vaelen Thorne?", 10308, AZUL),
     ("Volver", ROOT, GRIS)], sound="minecraft:block.amethyst_block.resonate", avq=[(CANSTART, 117)])

D[10308] = dialog(10308, "Van Hohenheim: El Canciller",
    acc("Suspira. Por primera vez, parece incómodo") + VH +
    "En Eldoria, toda magia que dobla el espacio pertenece a La Alta Concordia. Un portal sin registrar es un crimen; uno registrado, un privilegio. §5Vaelen Thorne§r guarda ese registro como un dragón guarda su oro.\n\n"
    "Él y yo nos conocemos. Digamos que no aprueba mis métodos... ni mi edad. §7Pero respeta la ley más que a sí mismo. Si le llevas mi carta y paga la tasa quien aprende, sellará tu nombre. Y entonces el pliegue será tuyo.",
    [("Entiendo. Volvamos al precio.", 10306, ORO), ("Volver", ROOT, GRIS)])

D[10307] = dialog(10307, "Van Hohenheim: Materia del vacío",
    acc("Abre el cuaderno por una página llena de círculos concéntricos y la gira hacia ti") + VH +
    "Primero, la materia. Para que un umbral no se cierre sobre tu cuerpo necesito anclarlo a cosas que ya viven entre dos lugares:\n\n"
    "§e· 16 perlas de ender\n· 4 fragmentos de eco§7 (de las ciudades antiguas, bajo tierra, donde camina el Guardián)§e\n· 8 obsidianas llorosas\n· 16 fragmentos de amatista§r\n\n"
    "Tráemelo todo. §7Y no mueras por el camino: no sé devolver la vida. Nadie sabe.§r\n\n§e§lMisión aceptada:§r El Umbral entre Mundos",
    [("Lo conseguiré.", -1, VERDE)], quest=117, sound="minecraft:block.enchantment_table.use", avq=[(CANSTART, 117)])

D[10309] = dialog(10309, "Van Hohenheim: La carta",
    acc("Señala la carta lacrada que llevas") + VH +
    "Llévasela al §5Gran Canciller Vaelen Thorne§r, en la Torre de La Alta Concordia, junto con §e1 moneda de oro§r: es la tasa de registro. Él no hace nada gratis, ni siquiera lo justo.\n\n"
    "§7Si te pregunta por mí, dile que sigo vivo. Le molestará.",
    [("Volver", ROOT, GRIS)], avq=[(ACTIVE, 119)])

D[10312] = dialog(10312, "Van Hohenheim: El umbral es tuyo",
    acc("Sonríe, cansado y sincero a la vez") + VH +
    "Lo noto: el flujo se dobla un poco a tu alrededor. Ya no lo necesitas a él ni a mí.\n\n"
    "Úsalo bien. Un portal sirve para llegar a tiempo a donde te necesitan... §7o para huir de lo que deberías afrontar. Yo usé el mío para lo segundo durante demasiados años.",
    [("Gracias, Hohenheim.", -1, ORO), ("Volver", ROOT, GRIS)], avq=[(AFTER, 119)])

# ---- Vaelen Thorne ----
D[10310] = dialog(10310, "Vaelen Thorne: La carta del alquimista",
    acc("Ve el lacre rojo antes de que saques la carta del todo. Sus dedos se tensan sobre el tomo de plata") + TH +
    "Hohenheim. Así que el viejo sigue respirando. §7Qué decepción.§r\n\n"
    "Si traes su carta y §e1 moneda de oro§r de tasa, examinaré tu petición. Si te falta algo, no me hagas perder el tiempo. La Torre no regala el espacio: §5lo administra§r.",
    [("« Volver", 9160, GRIS), ("Con permiso, Gran Canciller.", -1, GRIS)], avq=[(ACTIVE, 119)])
D[10311] = dialog(10311, "Vaelen Thorne: Registro de umbrales",
    acc("Ni siquiera levanta la vista") + TH +
    "Tu nombre figura en el registro de umbrales de La Alta Concordia. Cada portal que abras queda anotado en mis astrolabios. §7Cada uno.§r\n\n"
    "Si uno solo de ellos se abre dentro de una casa ajena, en una cripta sellada o en los salones de esta Torre... §cel mismo sello que te lo concedió te lo arrancará.",
    [("« Volver", 9160, GRIS), ("Entendido, Gran Canciller.", -1, GRIS)], avq=[(AFTER, 119)])

# ---- Misiones ----
Qd[117] = quest(117, "El Umbral entre Mundos I: Materia del vacío", 0,
    "Lleva a Van Hohenheim, en el Gremio de Valdoria, 16 perlas de ender, 4 fragmentos de eco, 8 obsidianas llorosas y 16 fragmentos de amatista.",
    acc("Hohenheim apoya las palmas sobre la mesa. Sin círculo, sin tiza: la materia se funde en una esfera negra que flota y zumba") + VH +
    "Bien. El ancla está hecha. Ahora necesito su eco: la huella que dejan quienes viven entre dos mundos al morir.\n\n"
    "Abate a §e20 endermans§r... §cy al Guardián§r de las ciudades antiguas. Sé lo que te pido. Por eso te lo pido a ti.",
    [], 800, completer="Van Hohenheim", completion=0, nextq=118,
    items=[item(0, "minecraft:ender_pearl", 16), item(1, "minecraft:echo_shard", 4), item(2, "minecraft:crying_obsidian", 8), item(3, "minecraft:amethyst_shard", 16)])
Qd[118] = quest(118, "El Umbral entre Mundos II: Los que caminan entre mundos", 2,
    "Abate a 20 endermans y a 1 Guardián (Warden) de las ciudades antiguas para capturar su eco.",
    acc("Cuando cae el último, la esfera de Hohenheim late en tu bolsa aunque está a leguas de ti. A su lado aparece una carta lacrada con un círculo rojo") + 
    "§6El eco ha sido capturado.§r Lleva la §eCarta sellada de Van Hohenheim§r y §e1 moneda de oro§r al §5Gran Canciller Vaelen Thorne§r, en la Torre de La Alta Concordia.\n\n§6✦ Has recibido la Carta sellada de Van Hohenheim.",
    [item(0, "minecraft:paper", 1, CARTA)], 1200, completion=1, nextq=119, kills=[("Enderman", 20), ("Warden", 1)])
Qd[119] = quest(119, "El Umbral entre Mundos III: El sello del Canciller", 0,
    "Entrega al Gran Canciller Vaelen Thorne, en la Torre de La Alta Concordia, la Carta sellada de Van Hohenheim y 1 moneda de oro como tasa de registro.",
    acc("Vaelen rompe el lacre con una uña. Lee en silencio. Al terminar, moja la pluma en tinta violeta y escribe tu nombre en un libro que no habías visto nunca") + TH +
    "«Registro de umbrales, entrada nueva». Que conste que no lo hago por él. Lo hago porque la ley lo permite... §7y porque prefiero saber dónde se abre cada portal de Eldoria.§r\n\n"
    "§5El pliegue se abre dentro de ti. Ahora sabes doblar el mundo.§r\n\n"
    "§6✦ Has aprendido: Portal y Dimensión de Bolsillo.§r\n§7Recibes además sus pergaminos, por si quieres inscribirlos en tu grimorio.",
    [], 2000, completer="Vaelen Thorne", completion=0,
    items=[item(0, "minecraft:paper", 1, CARTA), item(1, G, 1)], ignore_nbt=0)
Qd[119] = Qd[119].replace('"QuestCommand": ""', '"QuestCommand": "function sexyland:hohenheim_premio"')

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
open(O + "/hohenheim_premio.mcfunction", "w", encoding="utf-8").write("\n".join([
 "learnSpell learn irons_spellbooks:portal",
 "learnSpell learn irons_spellbooks:pocket_dimension",
 "createScroll irons_spellbooks:portal 3",
 "createScroll irons_spellbooks:pocket_dimension 1",
 'tellraw @s ["",{"text":"✦ ","color":"dark_purple"},{"text":"Has aprendido ","color":"light_purple"},{"text":"Portal","color":"gold","bold":true},{"text":" y ","color":"light_purple"},{"text":"Dimensión de Bolsillo","color":"gold","bold":true},{"text":". El umbral obedece a tu voluntad.","color":"light_purple"}]',
 "playsound minecraft:block.end_portal.spawn master @s ~ ~ ~ 0.6 1.2",
 ""]))
print("ok", sorted(D), sorted(Qd))
