# -*- coding: utf-8 -*-
# Gremio: El Juramento del Camino (mision de ascenso a Aventurero) - quests 54-57, dialogos 9986-9988
from gen import *
import os
O = OUT + "/juramento"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
ED = "§a§lEdergart:§r "
CY = "§6§lCynan:§r "
D = {}; Q = {}

CARTA = '{ "sexyland": { "carta_recomendacion": 1b }, %s, "Enchantments": [ { "id": "minecraft:unbreaking", "lvl": 1s } ], "HideFlags": 1 }' % nbt_display(
    "Carta de Recomendación del Gran Maestre", "dark_green",
    ["Lacrada con el sello del Gran Maestre del Gremio.", "Entrégasela a Edergart para ascender a Aventurero."], True)

Q[54] = quest(54, "El Juramento del Camino I: La Ruta del Páramo", 2,
    "Edergart te ha entregado el Juramento del Camino. La ruta de las caravanas está plagada de criaturas. Limpia el páramo: abate 10 zombis, 8 esqueletos y 6 arañas. Cynan te espera después para examinarte.",
    "§7§o(Al caer la última criatura, oyes un silbido a lo lejos. Es la señal de Cynan)§r\n\n§aRuta despejada.§r Ve a ver a §6Cynan§r al Gremio y llévale las pruebas que pide un veterano: §e3 perlas de ender, 6 de pólvora y 4 ojos de araña§r.",
    [item(0, S, 15)], 600, completion=1, nextq=55, kills=[("Zombie", 10), ("Skeleton", 8), ("Spider", 6)])

Q[55] = quest(55, "El Juramento del Camino II: El Ojo del Veterano", 0,
    "Lleva a Cynan, en el Gremio de Aventureros, 3 perlas de ender, 6 de pólvora y 4 ojos de araña como prueba de que sabes moverte por terreno peligroso.",
    "§7§o(Cynan revisa las pruebas una a una, sin prisa. Huele la pólvora, sopesa las perlas)§r\n\n" + CY +
    "No está mal. Nada mal. Muchos vuelven con la mitad y una excusa. Tú has vuelto con todo... y entero.\n\n"
    "Pero un aventurero no se mide por lo que mata, sino por lo que protege. Hay un campamento de saqueadores atacando las caravanas del Gremio. §6Encuéntralo y desmantélalo§r: 8 saqueadores, 2 vindicadores y la bruja que les cura las heridas.\n\n"
    "§7Vuelve con lo que encuentres allí. Edergart querrá el informe.",
    [item(0, G, 1)], 900, completer="Cynan", nextq=56,
    items=[item(0, "minecraft:ender_pearl", 3), item(1, "minecraft:gunpowder", 6), item(2, "minecraft:spider_eye", 4)])

Q[56] = quest(56, "El Juramento del Camino III: El Campamento", 2,
    "Cynan te ha encomendado desmantelar el campamento de saqueadores que ataca las caravanas del Gremio. Abate 8 saqueadores, 2 vindicadores y 1 bruja.",
    "§7§o(Entre los restos del campamento encuentras un estandarte desgarrado y una ballesta con el sello de una caravana robada)§r\n\n§aCampamento desmantelado.§r Lleva a §aEdergart§r, en el Gremio, §eun estandarte, una ballesta y una esmeralda§r como prueba para su informe.",
    [item(0, S, 20)], 1200, completion=1, nextq=57, kills=[("Pillager", 8), ("Vindicator", 2), ("Witch", 1)])

Q[57] = quest(57, "El Juramento del Camino IV: El Informe", 0,
    "Lleva a Edergart, en el Gremio de Aventureros, un estandarte blanco, una ballesta y una esmeralda recuperados del campamento.",
    "§7§o(Edergart extiende las pruebas sobre el mostrador, escribe durante largo rato y lacra el informe con cera verde. Desaparece en la trastienda. Cuando vuelve, trae otra carta, con otro sello)§r\n\n" + ED +
    "El Gran Maestre ha leído el informe de Cynan y el mío. No suele firmar nada a la primera... pero esta vez lo ha hecho.\n\n"
    "Toma. §2Carta de Recomendación del Gran Maestre§r. Cuando estés listo, entrégamela con la cuota de §e5 monedas de oro§r y te registraré como §2Aventurero del Gremio§r, con tu acreditación.\n\n"
    "§7Y recuerda: no es un trofeo. Es una responsabilidad.",
    [item(0, "minecraft:paper", 1, CARTA), item(1, S, 20)], 1500, completer="Edergart", nextq=-1,
    items=[item(0, "minecraft:white_banner", 1), item(1, "minecraft:crossbow", 1), item(2, "minecraft:emerald", 1)])

# Hub de ascenso (sustituye la opcion de la carta en el menu de Edergart)
D[9986] = dialog(9986, "Edergart: Ascender a Aventurero",
    "§7§o(Edergart cruza las manos sobre el registro)§r\n\n" + ED +
    "¿Quieres ser Aventurero de pleno derecho? Bien. Pero aquí no se asciende pagando: se asciende demostrando.\n\n"
    "Primero, §ael Juramento del Camino§r: una prueba de campo en cuatro partes, supervisada por Cynan. Si la superas, el Gran Maestre te dará su §2carta de recomendación§r.\n\n"
    "Con la carta y la cuota de §e5 oro§r, te registro como Aventurero y te entrego tu §2acreditación§r. Con ella podrás entrar en las zonas del Gremio reservadas a los aventureros.\n\n"
    "§7Tu rango de Afiliado quedará anotado en el registro. Lo que seas fuera del Gremio no cambia.",
    [("⚔ Acepto el Juramento del Camino.", 9987, VERDE),
     ("⚔ Traigo la carta del Gran Maestre (cuota: 5 oro).", 9336, ORO),
     ("Volver", 9330, GRIS)])

D[9987] = dialog(9987, "Edergart: El Juramento del Camino",
    "§7§o(Saca un pergamino largo, lo firma y lo sella con cera verde)§r\n\n" + ED +
    "Aquí tienes el §aJuramento del Camino§r. Cuatro partes:\n\n"
    "§f1.§r Limpia la ruta del páramo.\n§f2.§r Preséntate ante Cynan con pruebas de campo.\n§f3.§r Desmantela el campamento de saqueadores que te indique.\n§f4.§r Tráeme el informe.\n\n"
    "§7No hay prisa, pero tampoco atajos. Cynan sabe distinguir a quien hace el trabajo de quien lo compra.",
    [("Entendido. Me pongo en marcha.", -1, VERDE)], quest=54, avq=[(AFTER, 29), (CANSTART, 54)])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Q.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
print("ok", sorted(D), sorted(Q))
