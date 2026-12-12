# -*- coding: utf-8 -*-
# Cocina del Gremio: Gigi Diamond (cocinera), Quique Dacosta (cocinero) y el Chef (dialogos 10017-10028)
from gen import *
from cnpcfmt import fmt
import os
O = OUT + "/cocina"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
GI = "§d§lGigi Diamond:§r "; QU = "§6§lQuique Dacosta:§r "; CH = "§c§lChef Estufadus:§r "

def tienda(title):  # opcion de tipo ROL (abre la tienda del NPC)
    return (title, -3, ORO)

# ---------------- GIGI: cocinera de guisos, sopas y postres ----------------
D[10017] = dialog(10017, "Gigi Diamond · Cocinera del Gremio",
    "§7§o(Gigi se limpia las manos en el delantal y te sonríe por encima de una olla humeante)§r\n\n" + GI +
    "¡Bienvenido a la cocina del Gremio, cielo! Aquí nadie sale a los caminos con el estómago vacío. Que los monstruos huelen el hambre, ¿sabes?\n\n"
    "§7¿Qué te pongo?",
    [("🛒 Ver la tienda (guisos, sopas y postres)", -3, ORO),
     ("🍲 ¿Qué cocinas hoy?", 10018, BLANCO),
     ("¿Por qué es tan importante comer bien antes de salir?", 10019, VERDE),
     ("¿Algún chisme de la cocina?", 10020, MORADO),
     ("Ahora no, gracias.", -1, GRIS)],
    sound="minecraft:block.campfire.crackle")
D[10018] = dialog(10018, "Gigi: El menú de hoy",
    "§7§o(Remueve la olla y te acerca la cuchara para que huelas)§r\n\n" + GI +
    "Hoy hay §6guiso de ternera§r, §6sopa de pollo§r de la que resucita muertos, §6sopa de verduras§r para los que vienen del páramo con el cuerpo cortado, y §6estofado de pescado§r para los que vuelven de las ruinas hundidas.\n\n"
    "Y de postre, §dtarta de manzana§r y §dcheesecake de bayas§r. Los aventureros dicen que no se sale vivo de una mazmorra sin algo dulce en el cuerpo.\n\n"
    "§7Todo a precio de Gremio, que aquí no estamos para arruinar a nadie.",
    [("🛒 Ver la tienda", -3, ORO), ("Volver", 10017, GRIS)])
D[10019] = dialog(10019, "Gigi: Comer bien",
    "§7§o(Te señala con el cucharón, muy seria de repente)§r\n\n" + GI +
    "Porque una manzana te llena un rato, pero un §6buen guiso§r te sostiene toda la jornada. La comida elaborada te alimenta más, te dura más y te da fuerzas cuando la cosa se pone fea.\n\n"
    "He visto volver a aventureros con tres flechas en la espalda que solo aguantaron porque llevaban un estofado en la bolsa.\n\n"
    "§7Así que nada de salir con pan duro. Que luego me los traen en camilla.",
    [("Volver", 10017, GRIS)])
D[10020] = dialog(10020, "Gigi: Chismes de cocina",
    "§7§o(Baja la voz y mira a ambos lados)§r\n\n" + GI +
    "Dicen que §6Cynan§r se come tres raciones de guiso antes de cada ruta y luego jura que no tiene hambre.\n\n"
    "Que §aEdergart§r me pidió una vez la receta de la sopa... por escrito y con copia para el archivo.\n\n"
    "Y que el Chef guarda en la despensa unas especias que trajo del §cNether§r y que no deja tocar a nadie. Ni a mí.\n\n§7Tú no has oído nada, ¿eh?",
    [("Volver", 10017, GRIS)])

# ---------------- QUIQUE: cocinero de carnes, pescados y bocadillos ----------------
D[10021] = dialog(10021, "Quique Dacosta · Cocinero del Gremio",
    "§7§o(Quique da la vuelta a un filete en la plancha con un golpe de muñeca y te guiña un ojo)§r\n\n" + QU +
    "¡Hombre! Otro valiente que viene con hambre. Aquí la plancha no se apaga nunca, amigo. Ni de día ni de noche.\n\n"
    "§7¿Qué va a ser?",
    [("🛒 Ver la tienda (carnes, pescados y bocadillos)", -3, ORO),
     ("🥩 ¿Qué tienes en la plancha?", 10022, BLANCO),
     ("¿Qué me recomiendas para un viaje largo?", 10023, VERDE),
     ("¿Cómo acabaste cocinando para el Gremio?", 10024, MORADO),
     ("Luego vuelvo.", -1, GRIS)],
    sound="minecraft:block.fire.ambient")
D[10022] = dialog(10022, "Quique: La plancha",
    "§7§o(Señala la plancha con la espátula, orgulloso)§r\n\n" + QU +
    "§6Filete con patatas§r, §6salmón a la plancha§r, §6pollo asado§r y §6huevos con beicon§r para los madrugadores.\n\n"
    "Y para llevar, mis bocadillos: §6hamburguesa§r, §6bocadillo de pollo§r y §6wrap de cordero§r. Caben en la mochila y no se aplastan. Bueno... casi no se aplastan.\n\n"
    "§7Precio de Gremio, como Dios manda.",
    [("🛒 Ver la tienda", -3, ORO), ("Volver", 10021, GRIS)])
D[10023] = dialog(10023, "Quique: Para el camino",
    "§7§o(Cuenta con los dedos manchados de aceite)§r\n\n" + QU +
    "Para un viaje largo: §fbocadillos§r, que no necesitan fuego. Para una mazmorra: §fplatos fuertes§r, que te llenan del todo antes de bajar. Y para una pelea con un coloso... llévate de todo. Y mucho.\n\n"
    "§7Truco de cocinero: come antes de tener hambre. El que espera a tener hambre en mitad de un combate, no termina el combate.",
    [("Volver", 10021, GRIS)])
D[10024] = dialog(10024, "Quique: Su historia",
    "§7§o(Se ríe, sin dejar de cocinar)§r\n\n" + QU +
    "Yo era aventurero, ¿sabes? Duré dos rutas. En la segunda, un esqueleto me dejó la pierna como un colador y pensé: \"Quique, tú vales más para la sartén que para la espada\".\n\n"
    "Y aquí estoy. Ahora alimento a los que sí valen para la espada. §6Cada plato que sale de esta plancha es un aventurero que vuelve a casa§r. Eso también es luchar, a mi manera.",
    [("Volver", 10021, GRIS)])

# ---------------- CHEF: el jefe de cocina, sin tienda ----------------
D[10025] = dialog(10025, "Chef Estufadus · Jefe de Cocina",
    "§7§o(Un hombre corpulento con un gorro altísimo prueba una salsa, frunce el ceño, añade una pizca de algo y asiente satisfecho)§r\n\n" + CH +
    "En mi cocina se habla poco y se cocina mucho. Si vienes a comprar, habla con Gigi o con Quique. Si vienes a aprender... eso es otra cosa.\n\n"
    "§7Dime.",
    [("👨‍🍳 ¿Cuál es el secreto de su cocina?", 10026, ORO),
     ("🔥 ¿Es verdad lo de las especias del Nether?", 10027, ROJO),
     ("¿Qué ingredientes busca el Gremio?", 10028, VERDE),
     ("No le molesto más, Chef.", -1, GRIS)],
    sound="minecraft:block.smoker.smoke")
D[10026] = dialog(10026, "Chef: El secreto",
    "§7§o(Deja la cuchara y te mira por primera vez a los ojos)§r\n\n" + CH +
    "El secreto es que §6no hay secreto§r. Fuego paciente, ingredientes frescos y respeto por quien se lo va a comer.\n\n"
    "Un aventurero se juega la vida ahí fuera. Lo mínimo que le debemos es que su última comida antes de salir sea digna de un rey.\n\n"
    "§7Y que no sea la última, claro. Para eso cocinamos bien.",
    [("Volver", 10025, GRIS)])
D[10027] = dialog(10027, "Chef: Especias del Nether",
    "§7§o(Gruñe, pero se le escapa media sonrisa)§r\n\n" + CH +
    "Gigi habla demasiado.\n\n"
    "Sí. En mi despensa hay hongos carmesí, pimienta de las ruinas del Nether y una sal que solo se encuentra junto a los ríos de lava. Con eso hago platos que te calientan por dentro durante horas.\n\n"
    "§7Pero no se venden. Se ganan. Algún día, cuando alguien me traiga ingredientes que valgan la pena, cocinaré para él algo que no olvidará.",
    [("¿Qué ingredientes busca el Gremio?", 10028, VERDE), ("Volver", 10025, GRIS)])
D[10028] = dialog(10028, "Chef: Ingredientes",
    "§7§o(Repasa una lista clavada en la pared con un cuchillo)§r\n\n" + CH +
    "Carne fresca de las bestias del páramo. Pescado de las ruinas hundidas. Bayas de los bosques del norte. Y de vez en cuando, algo raro: frutos del §bAether§r, setas del §cNether§r, cosas del §5End§r...\n\n"
    "Los aventureros que traen buenos ingredientes siempre comen mejor en esta casa.\n\n§7Tenlo en cuenta la próxima vez que salgas.",
    [("Volver", 10025, GRIS)])

for k, v in D.items():
    v = v.replace('"OptionType": 0, "Title": "🛒', '"OptionType": 3, "Title": "🛒').replace('"Dialog": -3,', '"Dialog": -1,')
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
print("ok", sorted(D))
