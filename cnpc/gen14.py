# -*- coding: utf-8 -*-
# Acolito del Altar: dialogos (velas, colores, altar, lore)
from gen import *
import os
O = OUT + "/acolito"; os.makedirs(O + "/dialogs", exist_ok=True)
AC = "§6§lAcólito del Altar:§r "
D = {}
R = 9976  # raiz

def volver(extra=None):
    l = (extra or [])
    l.append(("Volver", R, GRIS))
    return l

GRUPOS = [("Velas de luto y memoria", 9978), ("Velas por los vivos", 9979), ("Velas de guerra y lealtad", 9980), ("Velas de esperanza y tierra", 9981)]

D[R] = dialog(R, "Acólito del Altar",
    "§7§o(El acólito deja la escoba apoyada en una columna y se sacude la cera de las manos)§r\n\n" + AC +
    "Bienvenido a la Catedral, viajero. Habla en voz baja: aquí hasta las piedras rezan.\n\n"
    "Cuido del §6Altar de las Almas§r por encargo del Sumo Sacerdote Mildr. Si traes una vela, yo la enciendo por ti. Si traes una ofrenda, la dejo junto a la cruz.\n\n"
    "§7¿En qué puedo ayudarte?",
    [("🕯 ¿Cómo ofrezco una vela?", 9977, ORO),
     ("🎨 ¿Qué significa cada color de vela?", 9982, AZUL),
     ("✝ Háblame del Altar de las Almas", 9983, BLANCO),
     ("¿Quién eres tú?", 9984, BLANCO),
     ("🤲 Quiero recoger mis ofrendas", 9989, VERDE),
     ("Que el Altísimo te guarde. Adiós.", -1, GRIS)],
    sound="minecraft:block.candle.extinguish")

D[9977] = dialog(9977, "Acólito: Ofrecer una vela",
    "§7§o(Junta las manos con paciencia)§r\n\n" + AC +
    "Es sencillo. §6Sostén la vela en la mano y tócame con ella§r (clic derecho). Yo la llevaré al altar, la encenderé y te diré qué significa su color.\n\n"
    "En cada hueco de la mesa caben §6hasta cuatro velas del mismo color§r. Si traes otra cosa que no sea una vela, la dejaré sobre el altar como §dofrenda§r, para que su memoria tenga casa aquí.\n\n"
    "Luego ve a la capilla del altar y compruébalo con tus propios ojos. §7Si el altar está lleno, te lo diré: no gastarás tu vela en vano.",
    volver([("🎨 ¿Qué significa cada color?", 9982, AZUL)]))

D[9982] = dialog(9982, "Acólito: Los colores de la cera",
    "§7§o(Señala las velas del altar, una a una)§r\n\n" + AC +
    "Cada cera habla distinto ante el Altísimo. El Sumo Sacerdote Mildr me enseñó sus significados, y yo se los enseño a quien pregunte.\n\n"
    "§7Pero recuerda: el color no cambia lo que el Altísimo escucha. Lo que importa es que sepas §fpor qué§7 la enciendes.\n\n§f¿Cuáles quieres conocer?",
    volver([(g[0], g[1], [BLANCO, ORO, ROJO, VERDE][i]) for i, g in enumerate(GRUPOS)]))

def grupo(did, titulo, intro, items):
    txt = "§7§o(" + intro + ")§r\n\n" + AC + "\n\n" + "\n\n".join("%s§l✦ %s§r§7: §f%s." % c for c in items)
    otros = [(g[0], g[1], GRIS) for g in GRUPOS if g[1] != did]
    return dialog(did, "Acólito: " + titulo, txt, otros + [("Volver a los colores", 9982, AZUL), ("Volver", R, GRIS)])

D[9978] = grupo(9978, "Luto y memoria", "Habla más bajo, como si los nombrados pudieran oírle", [
    ("§f", "Blanca", "por cada alma que te pese. Perdón y paz para los que se fueron"),
    ("§8", "Negra", "por los pecados que aún no te atreves a confesar. Recuerda la Vigilia de Cera Negra"),
    ("§d", "Magenta", "por los dioses caídos. Hasta lo divino merece ser recordado"),
    ("§7", "Gris", "por los olvidados, los que nadie nombra")])
D[9979] = grupo(9979, "Por los vivos", "Sonríe por primera vez", [
    ("§e", "Amarilla", "la luz del amanecer. Por los vivos que quieres proteger"),
    ("§d", "Rosa", "por el amor. Por quien te espera"),
    ("§6", "Naranja", "por el hogar que se dejó atrás"),
    ("§b", "Celeste", "por los inocentes y los niños")])
D[9980] = grupo(9980, "Guerra y lealtad", "Se endereza, con respeto", [
    ("§c", "Roja", "por la sangre derramada en batalla, la propia y la ajena"),
    ("§5", "Púrpura", "por la Corona y el Emperador. Lealtad"),
    ("§9", "Azul", "por la paz de quien no logra dormir"),
    ("§3", "Cian", "sabiduría, por los maestros que te enseñaron")])
D[9981] = grupo(9981, "Esperanza y tierra", "Acaricia una vela verde con cuidado", [
    ("§2", "Verde", "por los elfos y los bosques que guardaban. La primera de cada semana"),
    ("§a", "Lima", "esperanza. Por los comienzos nuevos"),
    ("§6", "Marrón", "por los campesinos y la tierra que nos alimenta"),
    ("§e", "Sin teñir", "una oración sencilla, sin pedir nada")])

D[9983] = dialog(9983, "Acólito: El Altar de las Almas",
    "§7§o(Mira hacia la capilla lateral, donde titilan las velas)§r\n\n" + AC +
    "El altar es nuevo. El Sumo Sacerdote lo mandó levantar después de una confesión... no me preguntes de quién, que no lo sé, y si lo supiera no lo diría.\n\n"
    "Dijo que nadie debería cargar solo con sus muertos. Así que ahí están: §6cada vela es un nombre que alguien se negó a olvidar§r.\n\n"
    "Lo que se deja en el altar no lo puede tocar nadie. Ni siquiera el fuego ni las explosiones. §7Es lo único en Valdoria que está a salvo de verdad.",
    volver([("🕯 ¿Cómo ofrezco una vela?", 9977, ORO)]))

D[9984] = dialog(9984, "Acólito: Quién soy",
    "§7§o(Se encoge de hombros con humildad)§r\n\n" + AC +
    "Nadie importante. Soy acólito del Sumo Sacerdote §6Mildr§r. Barro el suelo, cambio los cirios, preparo el incienso para la misa del alba... y escucho. Sobre todo escucho.\n\n"
    "Aquí la gente reza en voz alta cosas que no le cuenta a nadie más. Uno aprende mucho de Valdoria fregando el suelo de una catedral.",
    volver([("¿Qué se cuenta por la Catedral?", 9985, MORADO)]))

D[9985] = dialog(9985, "Acólito: Murmullos de la Catedral",
    "§7§o(Mira a ambos lados antes de hablar)§r\n\n" + AC +
    "Se cuentan muchas cosas...\n\n"
    "Que la §8Vigilia de Cera Negra§r todavía se huele algunas noches, y que Mildr no quiere hablar de ello.\n\n"
    "Que §5Aquel que Todo lo Ve§r se pasea entre estas columnas. El Ojo sin Párpado, lo llaman. No le mires mucho rato... o tú tampoco podrás dejar de ver.\n\n"
    "Que el §6Emperador Aldric§r viene poco, reza solo y deja una moneda de oro en el cepillo. Nunca dice por quién.\n\n"
    "Y que antes de la Corona, los §2elfos§r cantaban a la luna en los bosques. Ya no queda ninguno... pero a veces sus canciones aparecen talladas en piedra. Si encuentras una, tráela al altar.",
    volver())

D[9989] = dialog(9989, "Acólito: Recoger ofrendas",
    "§7§o(El acólito asiente, va hasta el altar y vuelve con las manos llenas)§r\n\n" + AC +
    "Aquí tienes lo que dejaste en el altar. Lo he cuidado como si fuera mío.\n\n"
    "§7Las velas no se devuelven: una vez encendidas, ya son del Altísimo. Si no habías dejado ninguna ofrenda, no tengo nada que darte.",
    volver())

for k, v in D.items():
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
print("ok", sorted(D))
