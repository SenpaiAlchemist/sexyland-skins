# -*- coding: utf-8 -*-
# Gremio: tablon de encargos de Edergart para Aventureros, por rango (quests 93-116, dialogos 10280-10296)
from gen import *
import json, os
O = OUT + "/tablon"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Qd = {}
EG = "§6§lEdergart:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
def sc(dtxt, minr):
    return dtxt.replace('"AvailabilityScoreboardObjective": "", "AvailabilityScoreboardType": 0, "AvailabilityScoreboardValue": 0',
                        '"AvailabilityScoreboardObjective": "sl_rango", "AvailabilityScoreboardType": 2, "AvailabilityScoreboardValue": %d' % (minr - 1), 1)
it = lambda i, iid, n: item(i, iid, n)
TIER = {10281: (2, "Recluta y Hoja Rasgada"), 10282: (4, "Caminante y Rastreador"), 10283: (6, "Veterano y Guardia"), 10284: (8, "Azote, Capitán y Campeón")}
CONTR = {k: [] for k in TIER}
n = [0]
def enc(tier, titulo, pitch, t1, kills, t2, items, final, rew, xp):
    i = n[0]; n[0] += 1
    g = 10285 + i; q1 = 93 + 2 * i; q2 = q1 + 1; minr = TIER[tier][0]
    D[g] = sc(dialog(g, "Tablón: " + titulo, pitch, [("✔ Lo cojo.", -1, VERDE)], quest=q1, avq=[(CANSTART, q1)]), minr)
    Qd[q1] = quest(q1, titulo + " I: " + t1[0], 2, t1[1],
        "§aHecho.§r Vuelve al Gremio y entrega a §6Edergart§r: §e" + t2[1] + "§r.", [], 0, completion=1, nextq=q2, kills=kills)
    Qd[q2] = quest(q2, titulo + " II: " + t2[0], 0, "Entrega a Edergart, en el mostrador del Gremio: " + t2[1] + ".",
        acc("Edergart cuenta las pruebas, moja la pluma y tacha el encargo del tablón") + EG + final, rew, xp,
        completer="Edergart", completion=0, items=items)
    CONTR[tier].append(("⚔ " + titulo, g))

# ---------- Recluta / Hoja Rasgada (rango 2+) ----------
T = 10281
enc(T, "Las Alcantarillas de Valdoria",
  acc("Señala un papel clavado con un cuchillo") + EG + "Los poceros dicen que en las alcantarillas hay pececillos de plata del tamaño de un gato y arañas en cada esquina. No bajan. Tú sí.\n\n§7Doce lepismas y seis arañas. Hilo y ojos de araña como prueba.",
  ("Bajo las Calles", "Abate 12 lepismas (silverfish) y 6 arañas."), [("Silverfish", 12), ("Spider", 6)],
  ("Las Pruebas", "6 de hilo y 2 ojos de araña"), [it(0, "minecraft:string", 6), it(1, "minecraft:spider_eye", 2)],
  "Los poceros ya han vuelto al trabajo. Quejándose, como siempre. Toma tu paga.", [it(0, S, 30)], 500)
enc(T, "Leña para el Invierno",
  acc("Sopla las manos") + EG + "El Gremio necesita leña antes de que llegue el frío, y los leñadores no salen de noche por culpa de lo que ronda el bosque.\n\n§7Limpia el bosque: diez zombis y seis esqueletos. Y trae treinta y dos troncos de roble.",
  ("El Bosque de Noche", "Abate 10 zombis y 6 esqueletos en los bosques cercanos."), [("Zombie", 10), ("Skeleton", 6)],
  ("La Leña", "32 troncos de roble"), [it(0, "minecraft:oak_log", 32)],
  "Bien. Este invierno nadie se congelará en el Gremio. Toma.", [it(0, S, 30)], 500)
enc(T, "La Granja de la Viuda Hollis",
  acc("Lee una carta escrita con mala letra") + EG + "Una viuda de las afueras dice que los creepers le revientan el gallinero cada noche. No paga mucho. Pero paga.\n\n§7Seis creepers. Tráeme la pólvora, que la usamos, y doce huevos que la mujer nos manda en agradecimiento.",
  ("El Gallinero", "Abate 6 creepers cerca de las granjas de las afueras."), [("Creeper", 6)],
  ("El Agradecimiento", "10 de pólvora y 12 huevos"), [it(0, "minecraft:gunpowder", 10), it(1, "minecraft:egg", 12)],
  "La señora Hollis te manda bendiciones. Yo te mando dinero, que es más útil.", [it(0, S, 40)], 600)
# ---------- Caminante / Rastreador (rango 4+) ----------
T = 10282
enc(T, "La Caravana del Desierto",
  acc("Desenrolla un mapa con manchas de arena") + EG + "Una caravana de especias cruza el desierto del sur. Los muertos resecos atacan a los camellos. La caravana paga en oro si llega entera.\n\n§7Doce zombis momificados. Pieles de conejo y cactus como prueba de que estuviste ahí.",
  ("Arena y Muerte", "Abate 12 zombis momificados (husks) en el desierto."), [("Husk", 12)],
  ("Las Pruebas del Desierto", "8 pieles de conejo y 4 cactus"), [it(0, "minecraft:rabbit_hide", 8), it(1, "minecraft:cactus", 4)],
  "La caravana ha llegado. Con todo el cargamento. Eso no pasaba desde hace meses. Toma.", [it(0, G, 1)], 1000)
enc(T, "El Puesto Helado",
  acc("Se frota los nudillos") + EG + "Perdimos contacto con el puesto de vigilancia del norte, en las tierras heladas. Los últimos mensajes hablaban de esqueletos que disparan flechas que congelan.\n\n§7Diez esqueletos errantes. Trae nieve y huesos para que el médico sepa qué les pasó.",
  ("El Norte Blanco", "Abate 10 esqueletos errantes (strays) en las tierras heladas."), [("Stray", 10)],
  ("El Informe del Norte", "16 bolas de nieve y 6 huesos"), [it(0, "minecraft:snowball", 16), it(1, "minecraft:bone", 6)],
  "El puesto vuelve a responder. Dos centinelas con congelación, pero vivos. Buen trabajo.", [it(0, G, 1)], 1000)
enc(T, "Mineral para la Forja",
  acc("Deja caer una lista larga sobre el mostrador") + EG + "Durnan necesita mineral para las armas de la guardia, y las minas están infestadas. No me mires así: esto también es trabajo de aventurero.\n\n§7Ocho zombis, seis esqueletos y cuatro creepers bajo tierra. Y el mineral.",
  ("Las Minas", "Abate 8 zombis, 6 esqueletos y 4 creepers."), [("Zombie", 8), ("Skeleton", 6), ("Creeper", 4)],
  ("El Encargo de Durnan", "16 lingotes de hierro, 8 de oro y 2 diamantes"), [it(0, "minecraft:iron_ingot", 16), it(1, "minecraft:gold_ingot", 8), it(2, "minecraft:diamond", 2)],
  "Durnan dice que con esto arma a media guardia. Toma tu parte.", [it(0, G, 1), it(1, S, 30)], 1200)
# ---------- Veterano / Guardia (rango 6+) ----------
T = 10283
enc(T, "Los Ahogados del Arrecife",
  acc("Señala una mancha de sal en el papel") + EG + "Los pescadores de la costa ya no salen. Dicen que los ahogados suben a las barcas de noche y arrastran a la gente al fondo. El Dios del Mar no tiene nada que ver. Eso espero.\n\n§7Quince ahogados. Fragmentos de prismarina y una concha de nautilo.",
  ("Bajo la Marea", "Abate 15 ahogados (drowned) en la costa."), [("Drowned", 15)],
  ("La Costa Segura", "6 fragmentos de prismarina y 1 concha de nautilo"), [it(0, "minecraft:prismarine_shard", 6), it(1, "minecraft:nautilus_shell", 1)],
  "Los pescadores han vuelto al agua. Y no han hecho preguntas, que es lo mejor. Toma.", [it(0, G, 2)], 1800)
enc(T, "La Fortaleza Olvidada",
  acc("Baja la voz") + EG + "Una fortaleza del Nether que creíamos vacía vuelve a tener guarnición. Alguien la está reocupando. No me gusta.\n\n§7Doce esqueletos marchitos y ocho cubos de magma. Verrugas del Nether y crema de magma.",
  ("La Guarnición", "Abate 12 esqueletos marchitos y 8 cubos de magma."), [("Wither Skeleton", 12), ("Magma Cube", 8)],
  ("Lo Que Cultivaban", "16 verrugas del Nether y 4 de crema de magma"), [it(0, "minecraft:nether_wart", 16), it(1, "minecraft:magma_cream", 4)],
  "Estaban cultivando verrugas. Eso es una despensa, no una guarnición. Alguien piensa quedarse. Toma, y no hables de esto.", [it(0, G, 2)], 1800)
enc(T, "La Mina Profunda",
  acc("Desliza un plano de túneles") + EG + "Los mineros han abierto una galería muy profunda, bajo la piedra negra. Ahora no vuelve nadie. Hace falta alguien con experiencia de verdad.\n\n§7Quince zombis, quince esqueletos y ocho creepers. Y lo que saquen de ahí abajo.",
  ("Bajo la Pizarra", "Abate 15 zombis, 15 esqueletos y 8 creepers en las profundidades."), [("Zombie", 15), ("Skeleton", 15), ("Creeper", 8)],
  ("El Fondo de la Mina", "8 fragmentos de amatista, 4 diamantes y 16 de redstone"), [it(0, "minecraft:amethyst_shard", 8), it(1, "minecraft:diamond", 4), it(2, "minecraft:redstone", 16)],
  "La galería vuelve a estar abierta. Y los mineros dicen que, al fondo, la roca... late. No quiero saberlo. Toma tu paga.", [it(0, G, 2), it(1, S, 30)], 2000)
# ---------- Azote / Capitán / Campeón (rango 8+) ----------
T = 10284
enc(T, "El Bastión Perdido",
  acc("Ni siquiera levanta la vista del libro") + EG + "Un bastión del Nether. Brutos, hoglins, piglins. Dentro hay restos antiguos que la Torre quiere y que el Gremio va a vender antes.\n\n§7Seis brutos, diez hoglins y diez piglins. Y los restos.",
  ("El Asalto", "Abate 6 brutos piglin, 10 hoglins y 10 piglins."), [("Piglin Brute", 6), ("Hoglin", 10), ("Piglin", 10)],
  ("Los Restos Antiguos", "2 restos ancestrales y 1 bloque de oro"), [it(0, "minecraft:ancient_debris", 2), it(1, "minecraft:gold_block", 1)],
  "La Torre va a pagar el doble por esto. Tu parte también es doble. Toma.", [it(0, G, 4)], 3500)
enc(T, "El Monumento Ahogado",
  acc("Abre un cofre del mostrador y saca una bolsa pesada") + EG + "Tres monumentos del océano, tres guardianes ancianos. Un mercader de Valdoria paga una fortuna por esponjas. Los débiles vuelven sin aire.\n\n§7Tres guardianes ancianos. Esponjas y prismarina.",
  ("Los Tres Monumentos", "Abate 3 guardianes ancianos."), [("Elder Guardian", 3)],
  ("El Cargamento", "2 esponjas y 16 fragmentos de prismarina"), [it(0, "minecraft:sponge", 2), it(1, "minecraft:prismarine_shard", 16)],
  "El mercader ha pagado sin regatear. Eso no lo había visto nunca. Toma.", [it(0, G, 4)], 3500)
enc(T, "Asalto a la Mansión",
  acc("Cierra la puerta del despacho antes de hablar") + EG + "La mansión del bosque oscuro. Ahí se esconde la gente que abastece a los asaltantes de los caminos. La Corona no puede entrar sin escándalo. El Gremio sí.\n\n§7Cuatro invocadores, diez vindicadores y diez vex. Tótems y esmeraldas.",
  ("La Mansión", "Abate 4 invocadores, 10 vindicadores y 10 vex."), [("Evoker", 4), ("Vindicator", 10), ("Vex", 10)],
  ("La Prueba para la Corona", "3 tótems de inmortalidad y 8 esmeraldas"), [it(0, "minecraft:totem_of_undying", 3), it(1, "minecraft:emerald", 8)],
  "Plácido va a deber al Gremio un favor muy grande. Y tú vas a cobrar uno muy gordo. Toma.", [it(0, G, 5)], 4500)

# ---------- Hubs ----------
for t, (minr, nom) in TIER.items():
    D[t] = sc(dialog(t, "Tablón: " + nom,
        acc("Recorre con el dedo los papeles clavados en el tablón") + EG + "Encargos para " + nom + ". Elige uno. Los que ya cerraste no vuelven a salir.",
        CONTR[t] + [("« Volver", 10280, GRIS)]), minr)
D[10280] = dialog(10280, "Edergart · Tablón de encargos",
    acc("Señala el tablón de corcho detrás del mostrador, lleno de papeles clavados") + EG +
    "Encargos hay siempre. Lo que no hay es gente que los cierre. Cada uno según su rango: no mando a un Recluta a un bastión del Nether.\n\n§7Cada encargo cerrado cuenta para tu rango en el Gremio.",
    [("✎ Lo Que Susurra en el Barro", 10152, MORADO),
     ("⚔ Encargos de Recluta y Hoja Rasgada", 10281, VERDE),
     ("⚔ Encargos de Caminante y Rastreador", 10282, AZUL),
     ("⚔ Encargos de Veterano y Guardia", 10283, ORO),
     ("⚔ Encargos de Azote, Capitán y Campeón", 10284, ROJO),
     ("« Volver", 9330, GRIS)], avq=[(AFTER, 57)])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
print("tablon:", len(D), "dialogos", len(Qd), "misiones", min(Qd), "-", max(Qd), "givers", 10285, "-", 10285 + n[0] - 1)
