# -*- coding: utf-8 -*-
# Gremio: jerarquia de 10 rangos + contratos de rango repartidos entre los Aventureros (quests 63-92, dialogos 10260-10274 y Edergart 9712-9719/9726-9729)
from gen import *
import json, os
O = OUT + "/rangos"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/quests", exist_ok=True)
D = {}; Qd = {}
RANGOS = ["", "Aspirante", "Recluta de Camino", "Hoja Rasgada", "Caminante de Frontera", "Rastreador de Ruinas",
          "Veterano de Ruta", "Guardia de Contratos", "Azote de la Brecha", "Capitán de Vanguardia", "Campeón del Gremio"]
SB_BIGGER = 2
def acc(t): return "§7§o(" + t + ")§r\n\n"

def with_score(dtxt, minr):
    # disponibilidad por marcador sl_rango > minr-1  (BIGGER)
    return dtxt.replace('"AvailabilityScoreboardObjective": "", "AvailabilityScoreboardType": 0, "AvailabilityScoreboardValue": 0',
                        '"AvailabilityScoreboardObjective": "sl_rango", "AvailabilityScoreboardType": %d, "AvailabilityScoreboardValue": %d' % (SB_BIGGER, minr - 1), 1)

APPLY = []
def contrato(i, npc, root, minr, voz, pitch, acepta, t1, kills, c1, t2, items, c2, rew, xp, sonido="", prueba=False):
    enc = root + 4; g = 10260 + i; q1 = 63 + 2 * i; q2 = q1 + 1
    titulo = ("Prueba de rango: " if prueba else "Contrato: ") + t1[0]
    req = "§8[Requiere rango: §e" + RANGOS[minr] + "§8 o superior]§r"
    D[enc] = dialog(enc, npc + ": Encargos", pitch + "\n\n" + req,
        [("⚔ Acepto el contrato.", g, VERDE), ("Volver", root, GRIS)], sound=sonido)
    D[g] = with_score(dialog(g, npc + ": " + titulo, acepta,
        [("Me pongo en marcha.", -1, VERDE)], quest=q1, avq=[(CANSTART, q1)]), minr)
    Qd[q1] = quest(q1, t1[0] + " I: " + t1[1], 2, t1[2], c1, [], 0, completion=1, nextq=q2, kills=kills)
    Qd[q2] = quest(q2, t1[0] + " II: " + t2[0], 0, t2[1], c2, rew, xp, completer=npc, completion=0, items=items)
    APPLY.append({"npc": npc, "root": root, "enc": enc, "giver": g, "q": [q1, q2], "min": minr, "prueba": prueba})

it = lambda i, iid, n: item(i, iid, n)
# ---------------- Rango 2+ ----------------
BE = "§b§lBell:§r "
contrato(0, "Bell Cranel", 10042, 2, BE,
  acc("Se rasca la nuca, nervioso") + BE + "Hay una cueva al norte del camino viejo que escupe arañas y esqueletos cada noche. Edergart dice que no es trabajo para mí solo... y tiene razón. ¿Me acompañas? Bueno, en realidad... ¿lo haces tú y yo te cuento lo que he visto?",
  acc("Te tiende un mapa dibujado a mano, con una cueva marcada en rojo") + BE + "Diez arañas de cueva y ocho esqueletos. Luego tráeme hilo y huesos: Edergart no paga sin pruebas.",
  ("Lo Que Baja de la Cueva", "Limpieza", "Abate 10 arañas de cueva y 8 esqueletos en las cuevas cercanas a Valdoria."),
  [("Cave Spider", 10), ("Skeleton", 8)], "§aLa cueva queda en silencio.§r Lleva a §bBell Cranel§r, en el Gremio, §e6 de hilo y 4 huesos§r.",
  ("Las Pruebas", "Lleva a Bell Cranel 6 de hilo y 4 huesos como prueba de la limpieza."),
  [it(0, "minecraft:string", 6), it(1, "minecraft:bone", 4)],
  acc("Cuenta los huesos dos veces y sonríe aliviado") + BE + "¡Gracias! Esta noche dormirá tranquila media calle. Toma tu parte... la mía también, que tú has hecho casi todo.",
  [it(0, S, 25)], 500, "minecraft:entity.player.levelup")
AS = "§a§lAsta:§r "
contrato(1, "Asta", 10060, 2, AS,
  acc("Golpea el puño contra la palma") + AS + "¡Hay brujas en los pantanos del sur echando maldiciones a los aldeanos! ¡Y zombis que antes eran aldeanos! ¡No pienso dejarlo así! ¡¿Te vienes?!",
  AS + "¡Cuatro brujas y seis aldeanos zombi! ¡Y tráete lo que suelten, que Edergart quiere pruebas de todo!",
  ("Maldiciones en el Pantano", "Las Brujas", "Abate 4 brujas y 6 aldeanos zombi en los pantanos al sur de Valdoria."),
  [("Witch", 4), ("Zombie Villager", 6)], "§aEl pantano deja de oler a azufre.§r Lleva a §aAsta§r §e8 de redstone y 4 de polvo de piedra luminosa§r.",
  ("Lo Que Dejaron", "Lleva a Asta 8 de redstone y 4 de polvo de piedra luminosa."),
  [it(0, "minecraft:redstone", 8), it(1, "minecraft:glowstone_dust", 4)],
  AS + "¡SÍ! ¡Así se hace! ¡Algún día seremos los mejores del Gremio, ya verás! Toma, te lo has ganado.",
  [it(0, S, 30)], 600)
# ---------------- Rango 3+ ----------------
NA = "§c§lNatsu:§r "
contrato(2, "Natsu Dragneel", 10172, 3, NA,
  acc("Le sale humo de la nariz") + NA + "Alguien está quemando cosas en el Nether y no soy yo. ¡Y eso me fastidia! Blazes y cubos de magma por todas partes. Esto es para alguien con callo, no para un recién llegado.",
  NA + "Ocho blazes y diez cubos de magma. Y me traes el polvo y la crema, que me los quiero comer. ...Es broma. Casi.",
  ("Fuego Ajeno", "Las Llamas", "Abate 8 blazes y 10 cubos de magma en el Nether."),
  [("Blaze", 8), ("Magma Cube", 10)], "§aEl calor del Nether ya no huele a sabotaje.§r Lleva a §cNatsu§r §e6 de polvo de blaze y 8 de crema de magma§r.",
  ("Las Brasas", "Lleva a Natsu Dragneel 6 de polvo de blaze y 8 de crema de magma."),
  [it(0, "minecraft:blaze_powder", 6), it(1, "minecraft:magma_cream", 8)],
  acc("Huele el polvo de blaze con cara de gourmet") + NA + "¡Esto sí es fuego del bueno! Toma tu paga. ¡Y la próxima vez vamos juntos, que me aburro!",
  [it(0, G, 1), it(1, S, 20)], 900, "minecraft:item.firecharge.use")
YU = "§c§lYuji:§r "
contrato(3, "Yuji Itadori", 10066, 3, YU,
  acc("Se cruje los nudillos") + YU + "En el cementerio de Valdoria no paran de levantarse. Zombis por tierra y fantasmas por el aire. Los enterradores ya no quieren ir. Hace falta alguien que no se asuste.",
  YU + "Veinte zombis y cuatro fantasmas. Tráeme carne podrida y membranas, para que el Sumo Sacerdote vea que no exagero.",
  ("Los Que No Descansan", "El Cementerio", "Abate 20 zombis y 4 fantasmas (phantoms) cerca de Valdoria."),
  [("Zombie", 20), ("Phantom", 4)], "§aEl cementerio vuelve a estar en silencio.§r Lleva a §cYuji Itadori§r §e12 de carne podrida y 3 membranas de fantasma§r.",
  ("Pruebas para la Catedral", "Lleva a Yuji Itadori 12 de carne podrida y 3 membranas de fantasma."),
  [it(0, "minecraft:rotten_flesh", 12), it(1, "minecraft:phantom_membrane", 3)],
  YU + "Buen trabajo. Los muertos deberían quedarse muertos, ¿sabes? ...Algunos, al menos. Toma tu paga.",
  [it(0, G, 1)], 900)
# ---------------- Rango 4+ ----------------
ZO = "§a§lZoro:§r "
contrato(4, "Roronoa Zoro", 10246, 4, ZO,
  acc("Abre un ojo") + ZO + "Hay saqueadores cortando la ruta del este. Iba a ir yo, pero el camino se movió. Necesito a alguien que sepa llegar. Y que no se asuste de un hacha.",
  ZO + "Diez saqueadores y tres vindicadores. Tráeme flechas y esmeraldas de lo que lleven. No te pierdas. ...No como yo, que yo no me pierdo.",
  ("La Ruta del Este", "Los Saqueadores", "Abate 10 saqueadores y 3 vindicadores en las rutas al este de Valdoria."),
  [("Pillager", 10), ("Vindicator", 3)], "§aLa ruta del este queda despejada.§r Lleva a §aRoronoa Zoro§r §e16 flechas y 3 esmeraldas§r.",
  ("El Botín", "Lleva a Roronoa Zoro 16 flechas y 3 esmeraldas."),
  [it(0, "minecraft:arrow", 16), it(1, "minecraft:emerald", 3)],
  ZO + "Nada mal. Toma. Y dime por dónde se sale del Gremio, que la puerta ha cambiado de sitio.",
  [it(0, G, 1), it(1, S, 30)], 1200)
NF = "§b§lNaofumi:§r "
contrato(5, "Naofumi Iwatani", 10036, 4, NF,
  acc("Cruza los brazos detrás de su escudo") + NF + "Un devastador está aplastando carros de mercancía en el cruce del río. Nadie lo quiere. Yo tampoco, pero alguien tiene que ponerse delante. Contigo, al menos, sería menos estúpido.",
  NF + "El devastador y ocho saqueadores que lo escoltan. Luego tráeme un escudo y hierro: los carros hay que reforzarlos.",
  ("El Cruce del Río", "La Bestia", "Abate 1 devastador y 8 saqueadores en los cruces de caminos."),
  [("Ravager", 1), ("Pillager", 8)], "§aEl cruce queda libre.§r Lleva a §bNaofumi Iwatani§r §e1 escudo y 8 lingotes de hierro§r.",
  ("Refuerzos", "Lleva a Naofumi Iwatani 1 escudo y 8 lingotes de hierro."),
  [it(0, "minecraft:shield", 1), it(1, "minecraft:iron_ingot", 8)],
  NF + "Bien. Los mercaderes me lo agradecerán a mí, como siempre. Toma tu parte; te la has ganado más que yo.",
  [it(0, G, 1), it(1, S, 30)], 1200)
# ---------------- Rango 5+ ----------------
FR = "§f§lFrieren:§r "
contrato(6, "Frieren", 10084, 5, FR,
  acc("Levanta la vista de un grimorio") + FR + "Hay invocadores en las mansiones del bosque. Hacen hablar a los muertos con espíritus pequeños, los vex. Es magia vieja. Más vieja de lo que deberían saber.",
  FR + "Dos invocadores y seis vex. Y tráeme un tótem y amatista. Quiero saber de dónde aprendieron esto.",
  ("Magia Prestada", "Los Invocadores", "Abate 2 invocadores (evokers) y 6 vex."),
  [("Evoker", 2), ("Vex", 6)], "§aLa magia de los invocadores se apaga.§r Lleva a §fFrieren§r §e1 tótem de inmortalidad y 4 fragmentos de amatista§r.",
  ("El Origen", "Lleva a Frieren 1 tótem de inmortalidad y 4 fragmentos de amatista."),
  [it(0, "minecraft:totem_of_undying", 1), it(1, "minecraft:amethyst_shard", 4)],
  acc("Examina el tótem durante mucho, mucho rato") + FR + "Esto viene de antes del Cónclave. Interesante. Toma tu paga. Yo me quedo esto... durante unos cien años.",
  [it(0, G, 2)], 1600, "minecraft:block.amethyst_block.chime")
RI = "§b§lRimuru:§r "
contrato(7, "Rimuru Tempest", 10228, 5, RI,
  acc("Por un momento su brazo se vuelve gelatina") + RI + "Hay limos en las ciénagas que atacan sin razón, y endermans que se acercan demasiado a la ciudad. La Gran Sabia dice que algo los está empujando. Quiero muestras.",
  RI + "Quince limos y tres endermans. Tráeme bolas de limo y perlas: con eso la Gran Sabia puede analizar qué les pasa.",
  ("Lo Que Empuja a los Monstruos", "Las Muestras", "Abate 15 limos (slimes) y 3 endermans."),
  [("Slime", 15), ("Enderman", 3)], "§aTienes las muestras.§r Lleva a §bRimuru Tempest§r §e16 bolas de limo y 2 perlas de ender§r.",
  ("El Análisis", "Lleva a Rimuru Tempest 16 bolas de limo y 2 perlas de ender."),
  [it(0, "minecraft:slime_ball", 16), it(1, "minecraft:ender_pearl", 2)],
  RI + "La Gran Sabia dice que... algo bajo Valdoria vibra a la misma frecuencia. Qué mal suena eso. Toma, te lo has ganado.",
  [it(0, G, 2)], 1600, "minecraft:entity.slime.squish")
# ---------------- Rango 6+ ----------------
KA = "§7§lKakashi:§r "
contrato(8, "Kakashi Hatake", 10222, 6, KA,
  acc("Cierra el libro naranja. Señal de que va en serio") + KA + "Las fortalezas del Nether tienen guardianes nuevos. Esqueletos marchitos que patrullan como soldados. Alguien les ha enseñado. Esto es para un veterano.",
  KA + "Diez esqueletos marchitos y seis blazes. Tráeme huesos y varas. ...Y vuelve. Esa parte es la importante.",
  ("Guardianes Enseñados", "Las Patrullas", "Abate 10 esqueletos marchitos y 6 blazes en las fortalezas del Nether."),
  [("Wither Skeleton", 10), ("Blaze", 6)], "§aLas patrullas se rompen.§r Lleva a §7Kakashi Hatake§r §e8 huesos y 6 varas de blaze§r.",
  ("El Informe", "Lleva a Kakashi Hatake 8 huesos y 6 varas de blaze."),
  [it(0, "minecraft:bone", 8), it(1, "minecraft:blaze_rod", 6)],
  KA + "Bien hecho. Quien abandona a sus compañeros es peor que basura... y tú has vuelto con todos. Toma.",
  [it(0, G, 2), it(1, S, 30)], 2000)
TO = "§8§lToji:§r "
contrato(9, "Toji Fushiguro", 10078, 6, TO,
  acc("Ni se levanta") + TO + "Un cliente que no quiere dar su nombre paga bien por limpiar un bastión del Nether. Brutos piglin y hoglins. No hago preguntas. Tú tampoco deberías.",
  TO + "Tres brutos y seis hoglins. Cuero y oro como prueba. Y si alguien pregunta, no me conoces.",
  ("Contrato sin Nombre", "El Bastión", "Abate 3 brutos piglin y 6 hoglins en un bastión del Nether."),
  [("Piglin Brute", 3), ("Hoglin", 6)], "§aEl bastión queda en silencio.§r Lleva a §8Toji Fushiguro§r §e8 de cuero y 2 bloques de oro§r.",
  ("El Cobro", "Lleva a Toji Fushiguro 8 de cuero y 2 bloques de oro."),
  [it(0, "minecraft:leather", 8), it(1, "minecraft:gold_block", 2)],
  acc("Cuenta el oro sin mirarte") + TO + "Correcto. Aquí está tu parte. El cliente está contento. Eso es todo lo que necesitas saber.",
  [it(0, G, 2), it(1, S, 30)], 2000)
# ---------------- Rango 7+ ----------------
KE = "§c§lKenshin:§r "
contrato(10, "Kenshin Himura", 10210, 7, KE,
  acc("Deja la escoba con cuidado") + KE + "Hay una aldea a dos días de Valdoria que los saqueadores han tomado con devastadores e invocadores. Este vagabundo no puede derribarlos solo, eso es. Necesito a alguien de confianza.",
  KE + "Dos devastadores y dos invocadores. Que la gente pueda volver a sus casas. Y tráeme los tótems, que no caigan en malas manos, sí señor.",
  ("La Aldea Tomada", "La Liberación", "Abate 2 devastadores y 2 invocadores para liberar una aldea."),
  [("Ravager", 2), ("Evoker", 2)], "§aLa aldea es libre.§r Lleva a §cKenshin Himura§r §e2 tótems de inmortalidad§r.",
  ("Lo Que No Debe Caer", "Lleva a Kenshin Himura 2 tótems de inmortalidad."),
  [it(0, "minecraft:totem_of_undying", 2)],
  acc("Hace una reverencia profunda") + KE + "Hoy nadie de esa aldea ha muerto. Ese es el mejor pago, eso es. Pero el Gremio también paga, así que tome.",
  [it(0, G, 3)], 2500)
ED = "§e§lEdward:§r "
contrato(11, "Edward Elric", 10178, 7, ED,
  acc("Dibuja un círculo en la mesa con tiza") + ED + "Los monumentos del océano tienen círculos grabados en la piedra. Círculos de transmutación. ¡Alguien en Eldoria sabe alquimia de verdad y la esconde bajo el agua! Necesito material.",
  ED + "Ocho guardianes y el guardián anciano. Tráeme fragmentos, cristales y una esponja. ¡Y no me mires la altura!",
  ("El Círculo Sumergido", "El Monumento", "Abate 8 guardianes y 1 guardián anciano en un monumento oceánico."),
  [("Guardian", 8), ("Elder Guardian", 1)], "§aEl monumento queda abierto.§r Lleva a §eEdward Elric§r §e8 fragmentos de prismarina, 4 cristales de prismarina y 1 esponja§r.",
  ("El Material", "Lleva a Edward Elric 8 fragmentos de prismarina, 4 cristales de prismarina y 1 esponja."),
  [it(0, "minecraft:prismarine_shard", 8), it(1, "minecraft:prismarine_crystals", 4), it(2, "minecraft:sponge", 1)],
  ED + "¡Lo sabía! Esto es un círculo de intercambio equivalente... y está incompleto a propósito. Toma tu paga. Y ni una palabra a la Torre.",
  [it(0, G, 3)], 2500, "minecraft:block.enchantment_table.use")
# ---------------- Pruebas de rango (8-10) ----------------
GU = "§4§lGuts:§r "
contrato(12, "Guts", 10096, 7, GU,
  acc("Clava la espada en el suelo. La hoja está mellada de mil batallas") + GU + "Edergart dice que quieres ser Azote de la Brecha. Ya has matado dragones y withers, ¿verdad? Bien. Eso lo hace cualquiera con suerte. Yo quiero ver si sobrevives a lo que se forjó en el fuego del Nether.",
  GU + "§cIgnis§r, el caballero de las llamas, y la §cMonstruosidad de Netherita§r. Los dos. Tráeme netherita y varas de blaze como prueba. Y no me hagas ir a buscarte.",
  ("La Brecha", "Los Forjados en Fuego", "Prueba de rango (Azote de la Brecha): abate a Ignis y a la Monstruosidad de Netherita."),
  [("Ignis", 1), ("Netherite Monstrosity", 1)], "§aLos forjados en fuego han caído.§r Lleva a §4Guts§r §e2 lingotes de netherita y 16 varas de blaze§r.",
  ("Los Restos", "Lleva a Guts 2 lingotes de netherita y 16 varas de blaze."),
  [it(0, "minecraft:netherite_ingot", 2), it(1, "minecraft:blaze_rod", 16)],
  acc("Te mira de arriba abajo. Asiente una sola vez") + GU + "Has vuelto. Eso ya es más de lo que hacen la mayoría. Ve a ver a Edergart: ya puedes pedir el rango.",
  [it(0, G, 8)], 8000, "minecraft:entity.wither.break_block", prueba=True)
ME = "§6§lMeliodas:§r "
contrato(13, "Meliodas", 10160, 8, ME,
  acc("Deja la jarra en la barra. Por una vez no sonríe") + ME + "¿Capitán de Vanguardia? Un capitán abre paso cuando nadie más puede. El Wither lo mata cualquier aventurero con prisa. Yo te pido tres monstruos que no salen en las canciones porque nadie volvió para cantarlas.",
  ME + "§6El Heraldo§r, §6Maledictus§r y el §6Wither§r. Los tres. Tráeme dos estrellas del Nether y netherita. Y luego te invito a una cerveza. Mala, pero gratis.",
  ("El Paso Imposible", "Los Tres Heraldos", "Prueba de rango (Capitán de Vanguardia): abate a The Harbinger, a Maledictus y al Wither."),
  [("The Harbinger", 1), ("Maledictus", 1), ("Wither", 1)], "§aLos tres han caído.§r Lleva a §6Meliodas§r §e2 estrellas del Nether y 4 lingotes de netherita§r.",
  ("El Trofeo de Vanguardia", "Lleva a Meliodas 2 estrellas del Nether y 4 lingotes de netherita."),
  [it(0, "minecraft:nether_star", 2), it(1, "minecraft:netherite_ingot", 4)],
  acc("Vuelve a sonreír y te sirve una jarra") + ME + "Eso es un capitán. Bebe, que te la has ganado. Y luego ve a ver a Edergart.",
  [it(0, G, 15)], 12000, "minecraft:ui.toast.challenge_complete", prueba=True)
GO = "§b§lGojō:§r "
contrato(14, "Satoru Gojō", 10072, 9, GO,
  acc("Se baja la venda. Sus ojos brillan como el cielo") + GO + "Campeón del Gremio, ¿eh? El último escalón antes del Gran Maestre. El dragón del End ya no te asusta, se te nota. Así que vamos con lo que de verdad reina en las profundidades y en el vacío.",
  GO + "§bEl Leviatán§r del abismo, el §bGuardián del End§r y §bEscila§r. Los tres. Tráeme élitros, la cabeza de un dragón y una estrella del Nether. Y no te preocupes, si mueres te recordaré. Un ratito.",
  ("El Último Escalón", "Los Señores del Abismo", "Prueba de rango (Campeón del Gremio): abate a The Leviathan, al Ender Guardian y a Scylla."),
  [("The Leviathan", 1), ("Ender Guardian", 1), ("Scylla", 1)], "§aLos señores del abismo han caído.§r Lleva a §bSatoru Gojō§r §e1 élitro, 1 cabeza de dragón y 1 estrella del Nether§r.",
  ("La Corona del Abismo", "Lleva a Satoru Gojō 1 élitro, 1 cabeza de dragón y 1 estrella del Nether."),
  [it(0, "minecraft:elytra", 1), it(1, "minecraft:dragon_head", 1), it(2, "minecraft:nether_star", 1)],
  acc("Aplaude despacio, sonriendo") + GO + "Vale, eso sí ha sido impresionante. Casi tanto como yo. Ve a ver a Edergart, Campeón.",
  [it(0, G, 25)], 20000, "minecraft:entity.ender_dragon.death", prueba=True)

# ---------------- Edergart: rangos (los resultados los decide el script) ----------------
EG = "§6§lEdergart:§r "
D[9728] = dialog(9728, "Edergart · Rangos del Gremio",
    acc("Saca un libro distinto, más grueso, con el lomo gastado") + EG +
    "Ser Aventurero no te hace nadie. Te hace §eRecluta§r. Por encima hay diez peldaños y solo el Gran Maestre está más arriba.\n\n"
    "Se sube con §econtratos cumplidos§r: cada encargo que cierras queda en mi registro. A partir de cierto punto pido §epruebas§r y §ecuota§r, y los tres últimos rangos exigen un §econtrato de prueba§r que te dará un aventurero veterano.\n\n§7Pregunta por tu rango y te digo cuánto te falta.",
    [("✦ Quiero ascender de rango.", 9712, ORO), ("✦ ¿Cuáles son los rangos?", 9729, BLANCO), ("Volver", 9986, GRIS)])
D[9729] = dialog(9729, "Edergart · La escala del Gremio",
    EG + "Apréndetela, que no la repito:\n\n"
    "§71.§r Aspirante  §82.§r Recluta de Camino  §73.§r Hoja Rasgada\n§74.§r Caminante de Frontera  §75.§r Rastreador de Ruinas\n§76.§r Veterano de Ruta  §77.§r Guardia de Contratos\n§78.§r §5Azote de la Brecha§r  §79.§r §6Capitán de Vanguardia§r\n§710.§r §6§lCampeón del Gremio§r\n\n"
    "§7Los contratos los reparten los aventureros del Gremio: mira quién tiene una §6estrella§7 sobre la cabeza.",
    [("« Volver", 9728, GRIS)])
D[9712] = dialog(9712, "Edergart · Ascenso de rango", acc("Abre el libro de contratos y repasa tu historial línea a línea") + EG + "Veamos qué pesa tu nombre...", [])
D[9713] = dialog(9713, "Edergart · Rango concedido",
    acc("Tacha una línea, escribe otra y sopla la tinta") + EG + "Hecho. Tu nuevo rango queda en el registro y en tu ficha.\n\n§7No es un premio. Es más trabajo.",
    [("« Volver", 9728, GRIS), ("Hasta luego, Edergart.", -1, GRIS)])
D[9714] = dialog(9714, "Edergart · Historial insuficiente",
    acc("Cierra el libro") + EG + "No te llega. Los rangos se ganan con contratos cumplidos, no con ganas.\n\n§7Te he dejado tus cifras en el chat.",
    [("« Volver", 9728, GRIS), ("Hasta luego, Edergart.", -1, GRIS)])
D[9715] = dialog(9715, "Edergart · Faltan pruebas o cuota",
    acc("Golpea el mostrador con la pluma") + EG + "Tu historial alcanza, pero para este rango pido pruebas de campo y la cuota. Sin las dos cosas, no firmo.\n\n§7Lo que falta te lo he anotado en el chat.",
    [("« Volver", 9728, GRIS), ("Hasta luego, Edergart.", -1, GRIS)])
D[9716] = dialog(9716, "Edergart · Falta la prueba",
    acc("Niega despacio") + EG + "Para este rango no basta con papeleo. Hay un contrato de prueba que tienes que cerrar tú. Te lo dará el aventurero que te indico en el chat.",
    [("« Volver", 9728, GRIS), ("Hasta luego, Edergart.", -1, GRIS)])
D[9717] = dialog(9717, "Edergart · Campeón",
    acc("Por primera vez, casi sonríe") + EG + "Eres Campeón del Gremio. Por encima solo está el Gran Maestre, y ese puesto no se pide en mi mostrador.",
    [("« Volver", 9728, GRIS), ("Hasta luego, Edergart.", -1, GRIS)])
D[9718] = dialog(9718, "Edergart · Solo Aventureros",
    acc("Ni levanta la vista") + EG + "Los rangos son para Aventureros. Primero el Juramento del Camino.",
    [("« Volver", 9986, GRIS), ("Hasta luego, Edergart.", -1, GRIS)])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Qd.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("rangos:", len(D), "dialogos", len(Qd), "misiones", sorted(Qd)[0], "-", sorted(Qd)[-1])
