# -*- coding: utf-8 -*-
# Adrian Esguero, Guardia del Gremio: menu de dialogo con lore (dialogos 9990-9995)
from gen import *
from cnpcfmt import fmt
import os, re
O = OUT + "/guardia"; os.makedirs(O + "/dialogs", exist_ok=True)
GU = "§e§lAdrián Esguero:§r "
NAME = "Adrián"
D = {}
R = 9990

def cmd_opt(title, did, color):
    # opcion de tipo comando que abre el siguiente dialogo (funciona con showDialog)
    return (title, did, color)

D[R] = dialog(R, "Adrián Esguero · Guardia del Gremio",
    "§7§o(El guardia se cuadra, apoya la mano en la empuñadura y te mira de arriba abajo)§r\n\n" + GU +
    "Alto. Esta es la puerta de la §aZona de Aventureros§r del Gremio. Detrás solo pasan quienes llevan la §2acreditación§r.\n\n"
    "§7¿Qué quieres?",
    [("🗝 Presento mi acreditación de Aventurero", 9995, VERDE),
     ("¿Qué hay detrás de esta puerta?", 9991, BLANCO),
     ("¿Cómo consigo la acreditación?", 9992, ORO),
     ("¿Quién eres tú?", 9993, BLANCO),
     ("¿Qué se cuenta por los caminos?", 9994, MORADO),
     ("Nada. Sigue con tu guardia.", -1, GRIS)],
    sound="minecraft:item.armor.equip_iron")

D[9991] = dialog(9991, "Adrián: La Zona de Aventureros",
    "§7§o(Señala la puerta de netherita con el pulgar)§r\n\n" + GU +
    "Ahí dentro está lo que el Gremio guarda para los suyos: §ael tablón de contratos de rango§r, las §6Arcas del Gremio§r, la mesa de encantamientos y la sala donde se reparten los encargos que no se cuelgan en la plaza.\n\n"
    "Encargos de verdad. De los que pagan bien... y de los que no todos vuelven.\n\n"
    "§7Por eso la puerta es de netherita. No se abre a golpes, ni con ganzúas, ni con labia. Solo conmigo.",
    [("¿Cómo consigo la acreditación?", 9992, ORO), ("Volver", R, GRIS)])

D[9992] = dialog(9992, "Adrián: La acreditación",
    "§7§o(Cuenta con los dedos, como quien lo ha explicado cien veces)§r\n\n" + GU +
    "Tres pasos, sin atajos:\n\n"
    "§f1.§r Afíliate al Gremio en el mostrador de §aEdergart§r.\n"
    "§f2.§r Supera el §aJuramento del Camino§r: Edergart te da el contrato y §6Cynan§r te examina en el campo.\n"
    "§f3.§r Con la §2carta del Gran Maestre§r y la cuota, Edergart te registra como Aventurero y te entrega tu §2Ficha§r.\n\n"
    "Esa ficha es tu acreditación. Es personal: lleva tu nombre y tu sello. §7Si me enseñas la de otro, lo sabré.",
    [("🗝 Presento mi acreditación de Aventurero", 9995, VERDE), ("Volver", R, GRIS)])

D[9993] = dialog(9993, "Adrián: Quién soy",
    "§7§o(Se ríe por lo bajo, sin soltar la espada)§r\n\n" + GU +
    "Adrián Esguero, para servirte. Doce inviernos en esta puerta.\n\n"
    "Antes fui escolta de caravanas por la ruta del páramo, hasta que una manada de lobos me dejó esta cojera de recuerdo. Cynan me sacó de allí a hombros. Desde entonces le debo una... y el Gremio me dio esta puerta.\n\n"
    "§7He visto entrar a muchos novatos con ínfulas. Y salir a pocos con las mismas ganas.",
    [("¿Qué se cuenta por los caminos?", 9994, MORADO), ("Volver", R, GRIS)])

D[9994] = dialog(9994, "Adrián: Rumores del camino",
    "§7§o(Baja la voz y se asegura de que nadie escucha)§r\n\n" + GU +
    "Los que vuelven de fuera cuentan cosas raras.\n\n"
    "Que hay §cbestias bajando de las montañas§r en épocas que no les tocan. Que algunas caravanas llegan con la mitad de la carga y nadie sabe explicar dónde quedó el resto. Que de noche, en el páramo, se ven §5luces moradas§r donde antes no había nada.\n\n"
    "Y que en la Torre de la Concordia andan nerviosos. Cuando los arcanos se ponen nerviosos, los demás deberíamos estarlo el doble.\n\n"
    "§7Si coges encargos de rango, abre bien los ojos.",
    [("Volver", R, GRIS)])

D[9995] = dialog(9995, "Adrián: La acreditación, por favor",
    "§7§o(Extiende la mano enguantada)§r\n\n" + GU +
    "A ver esa ficha...\n\n§7(Si la llevas en el inventario, el guardia la examinará y te abrirá la puerta.)",
    [("Volver", R, GRIS)])

for k, v in D.items():
    # opciones de dialogo -> opciones de comando (abren el siguiente dialogo); la de presentar marca al jugador
    def rep(m):
        did = m.group(2)
        cmd = "tag @dp add sl_guardia_presenta" if did == "9995" else "noppes dialog show @dp %s %s" % (did, NAME)
        return '"OptionType": 4, "Title": %s, "Dialog": %s, "DialogCommand": "%s"' % (m.group(1), did, cmd)
    v = re.sub(r'"OptionType": 1, "Title": ("(?:[^"\\]|\\.)*"), "Dialog": (\d+), "DialogCommand": ""', rep, v)
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
print("ok", sorted(D))
