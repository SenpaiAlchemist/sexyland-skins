# -*- coding: utf-8 -*-
# Cocina del Gremio (v2, fantasia oscura): Gigi Diamond (10017-10020), Quique Dacosta (10021-10024), Querricus Estufadus (10025-10028)
from gen import *
from cnpcfmt import fmt
import os
O = OUT + "/cocina"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
GI = "§d§lGigi Diamond:§r "; QU = "§6§lQuique Dacosta:§r "; CH = "§c§lQuerricus Estufadus:§r "
SHOP = -3  # opcion de tipo Rol (abre la tienda)

# ================= QUERRICUS ESTUFADUS · Chef Jefe =================
D[10025] = dialog(10025, "Querricus Estufadus · Chef Jefe del Gremio",
    "§7§o(Un hombre ancho como una puerta golpea un cuchillo de carnicero contra la piedra de afilar. No levanta la vista. Las brasas del horno le pintan la cara de rojo)§r\n\n" + CH +
    "Esto es una cocina de batalla, no una taberna. Aquí se forja lo que os mantiene en pie cuando el acero ya no basta.\n\n§7Habla rápido. El fuego no espera.",
    [("⚔ ¿Qué clase de cocina es esta?", 10026, ORO),
     ("☠ ¿Qué se oye entre fogones?", 10027, ROJO),
     ("🛒 Quiero un plato fuerte (abrir tienda)", SHOP, VERDE),
     ("Me retiro, Chef.", -1, GRIS)],
    sound="minecraft:block.grindstone.use")
D[10026] = dialog(10026, "Querricus: La forja del estómago",
    "§7§o(Deja el cuchillo y señala los hornos como un armero señala sus yunques)§r\n\n" + CH +
    "Un armero templa el acero. Yo templo a los hombres. Un aventurero sin comer es una espada sin filo: brilla un rato y se parte al primer golpe.\n\n"
    "§6Edergart§r me exige un registro de cada ración que sale por esa puerta. Que lo apunte. Yo no cocino para su libro: cocino para que vuelvan.\n\n"
    "Y §6Cynan§r sabe lo que vale esto. Le he visto volver del páramo con la boca llena de ceniza y pedir mi estofado antes que al médico.\n\n"
    "§7Para el camino largo: carne, grasa y pan. Para la mazmorra: un plato completo antes de bajar. Para el frío: lo que sea, pero caliente.",
    [("☠ ¿Qué se oye entre fogones?", 10027, ROJO), ("🛒 Abrir tienda", SHOP, VERDE), ("Volver", 10025, GRIS)])
D[10027] = dialog(10027, "Querricus: Lo que se oye entre fogones",
    "§7§o(Baja la voz. Por primera vez, mira hacia la puerta)§r\n\n" + CH +
    "Las cocinas oyen más que los confesionarios. Los aventureros hablan con la boca llena.\n\n"
    "Hablan de §cballestas sin marca§r en los caminos del norte. Hombres bien armados, bien pagados, sin escudo de ninguna casa. Y todos saben quién paga sin poner su nombre: §6la Corona§r.\n\n"
    "Hablan de que bajo la plaza hay algo clavado. Una §5espada que no es espada, sino cerrojo§r. Y que cuando tiembla el suelo de Valdoria, lo que tiembla es lo que esa espada mantiene cerrado.",
    [("¿Y los temblores?", 10028, MORADO), ("Volver", 10025, GRIS)])
D[10028] = dialog(10028, "Querricus: Temblores",
    "§7§o(Una de las ollas vibra sobre el fuego. Querricus la sujeta con la mano desnuda, sin inmutarse)§r\n\n" + CH +
    "¿Lo has notado? Las cucharas tintinean solas algunas noches. La sopa hace ondas sin que nadie la toque.\n\n"
    "La Catedral dice que es castigo. La §bTorre de Valyria§r no dice nada, que es peor. Y anteayer un pinche encontró en el saco de harina una nota con un §5ojo sin párpado§r dibujado. Sin palabras. Solo el ojo.\n\n"
    "§7La quemé en el horno. Algunas cosas es mejor no guardarlas en la despensa.",
    [("Volver", 10025, GRIS)])

# ================= GIGI DIAMOND · Caldos y bebidas =================
D[10017] = dialog(10017, "Gigi Diamond · Caldos y bebidas del Gremio",
    "§7§o(Gigi aparta una olla del fuego con un trapo grueso, te mira de arriba abajo y frunce el ceño al ver tus manos)§r\n\n" + GI +
    "Tienes los dedos morados y ojeras de tres noches. Siéntate un momento antes de que te caigas. Aquí nadie sale al camino helado por dentro.",
    [("🍲 ¿Qué me recomiendas para aguantar ahí fuera?", 10018, BLANCO),
     ("☠ ¿Qué cuentan los que vuelven?", 10019, MORADO),
     ("🛒 Algo caliente, por favor (abrir tienda)", SHOP, VERDE),
     ("Estoy bien, gracias, Gigi.", -1, GRIS)],
    sound="minecraft:block.campfire.crackle")
D[10018] = dialog(10018, "Gigi: Aguantar ahí fuera",
    "§7§o(Te sirve un cuenco humeante sin preguntar)§r\n\n" + GI +
    "El frío no mata de golpe. Te roba las fuerzas poco a poco, hasta que fallas un paso en una cornisa. Un caldo caliente te devuelve el cuerpo. Una bebida caliente, el ánimo.\n\n"
    "§6Cynan§r siempre se lleva dos termos de sidra antes de una ruta. Dice que no es por él, que es para el que encuentre herido por el camino.\n\n"
    "§6Edergart§r, en cambio, me pidió un día la receta del guiso \"para el archivo\". Le di la receta... y le di también un cuenco. Llevaba dos días sin comer por cuadrar contratos.\n\n"
    "§7Lleva provisiones ligeras: no ocupan, no se estropean y te sostienen hasta la próxima hoguera.",
    [("☠ ¿Qué cuentan los que vuelven?", 10019, MORADO), ("🛒 Abrir tienda", SHOP, VERDE), ("Volver", 10017, GRIS)])
D[10019] = dialog(10019, "Gigi: Lo que cuentan los que vuelven",
    "§7§o(Se seca las manos, despacio, mirando a la puerta)§r\n\n" + GI +
    "Cuentan cosas que no me gustan. Que los peregrinos que vuelven de la Catedral traen §bAgua Bendita§r y no saben bien quién se la ha dado. Que alguien entre los cirios habla con voz dulce y responde a todo.\n\n"
    "Mi abuela decía que hay que desconfiar de §5la serpiente que ofrece respuestas§r. Las respuestas buenas cuestan; las gratis, se pagan después.\n\n"
    "§7Y de la Torre... de la Torre no cuenta nada nadie. Los de la Concordia comen aquí y no dicen ni gracias.",
    [("¿Qué pasa con la Torre?", 10020, AZUL), ("Volver", 10017, GRIS)])
D[10020] = dialog(10020, "Gigi: La Torre de Valyria",
    "§7§o(Remueve la olla con más fuerza de la necesaria)§r\n\n" + GI +
    "La §bAlta Concordia§r guarda sus secretos como yo guardo la sal: bajo llave y sin dejar que nadie mire. Pero sus aprendices tienen frío como todos, y vienen a por caldo cuando nadie les ve.\n\n"
    "Uno me dijo, temblando, que en la Torre hay salas donde los sellos zumban de noche. Que el zumbido se oye más fuerte cuando tiembla la plaza.\n\n"
    "§7Le di doble ración. No por lo que contó, sino por cómo le temblaban las manos.",
    [("Volver", 10017, GRIS)])

# ================= QUIQUE DACOSTA · Despensero de raciones =================
D[10021] = dialog(10021, "Quique Dacosta · Despensero del Gremio",
    "§7§o(Quique carga dos sacos de harina a la vez, los suelta de golpe en el mostrador y resopla apartándose el pelo de la cara)§r\n\n" + QU +
    "¡Otro! Hoy no paran. A ver, rápido: ¿pan, fiambre, raciones secas o algo dulce para engañar al estómago? Y si quieres cotilleo, el cotilleo es gratis... pero se escucha mientras compras.",
    [("🥖 ¿Qué raciones me llevo para el camino?", 10022, BLANCO),
     ("☠ Suéltalo, ¿qué se cuenta?", 10023, MORADO),
     ("🛒 Pan y raciones (abrir tienda)", SHOP, VERDE),
     ("Otro día, Quique.", -1, GRIS)],
    sound="minecraft:item.bundle.drop_contents")
D[10022] = dialog(10022, "Quique: Raciones para el camino",
    "§7§o(Te va poniendo cosas en las manos mientras habla, sin esperar respuesta)§r\n\n" + QU +
    "Pan: no falla. Fiambre: aguanta días. Algas secas: feas, pero no se pudren nunca. Y galletas, que en una cueva a oscuras una galleta vale más que una espada.\n\n"
    "§6Edergart§r me obliga a apuntar cada ración en su libro. ¡Cada una! Si un día se pierde una galleta, me manda al tribunal.\n\n"
    "§6Cynan§r me enseñó lo de la comida de emergencia: un bolsillo que no se toca. Nunca. Solo cuando ya no queda nada. §7\"Ese bolsillo te salva la vida\", dice. Y mira, él sigue vivo.",
    [("☠ ¿Qué se cuenta?", 10023, MORADO), ("🛒 Abrir tienda", SHOP, VERDE), ("Volver", 10021, GRIS)])
D[10023] = dialog(10023, "Quique: Lo que se cuenta",
    "§7§o(Se inclina sobre el mostrador, encantado de tener público)§r\n\n" + QU +
    "Pues mira: el carretero que nos trae la harina dice que vio §cballestas sin marca§r en el paso del norte. Gente seria, nada de bandidos. Dice que llevaban botas de la Corona. ¡Botas! Que se las vio él.\n\n"
    "Y un aventurero borracho juró anoche que bajo la plaza hay una §5espada-cerrojo§r y que cada vez que tiembla el suelo, alguien de la Torre baja a mirarla de noche.\n\n"
    "§7Y lo más raro... hay notas. Con un ojo dibujado. Un ojo sin párpado.",
    [("¿Notas con un ojo?", 10024, ROJO), ("Volver", 10021, GRIS)])
D[10024] = dialog(10024, "Quique: El ojo sin párpado",
    "§7§o(De repente se pone serio y baja la voz de verdad)§r\n\n" + QU +
    "Aparecen en los sacos de grano, entre las cajas de raciones, una vez dentro de una hogaza. Nadie las mete, nadie las ve llegar. Un papel, un §5ojo sin párpado§r, y nada más.\n\n"
    "El Chef las quema todas. Gigi reza cuando encuentra una. Yo... yo las guardo. Tengo seis.\n\n"
    "§7No se lo digas a nadie. Si Edergart se entera, me lo apunta en el libro.",
    [("Volver", 10021, GRIS)])

for k, v in D.items():
    v = v.replace('"OptionType": 0, "Title": "🛒', '"OptionType": 3, "Title": "🛒').replace('"Dialog": -3,', '"Dialog": -1,')
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
print("ok", sorted(D))
