# -*- coding: utf-8 -*-
# Yami Sukehiro, Capitan de los Toros Negros: regalo de Navidad (para SirCalus) y senda de la Antimagia
# Dialogos 10450-10520, misiones 126-133, funciones sexyland:yami/*
import os, json
from gen import *
from cnpcfmt import fmt
O = OUT + "/yami"
for d in ("dialogs", "quests", "functions"): os.makedirs(O + "/" + d, exist_ok=True)
D = {}; Q = {}; F = {}
UUID = "40c863d2-4fc2-4d3e-91ed-1b5de2941d71"
Y = "§4§lYami:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
NEGRO = 11141120  # rojo oscuro
def fcmd(name): return "execute as @dp at @s run function sexyland:yami/" + name

def dlg(did, title, text, opts, fx=None, quest=-1, avq=None, score=None, sound=""):
    s = dialog(did, title, text, opts, quest=quest, sound=sound, avq=avq)
    if fx: s = s.replace('"DialogCommand": ""', '"DialogCommand": ' + js(fcmd(fx)))
    if score is not None:
        s = s.replace('"AvailabilityScoreboardObjective": "", "AvailabilityScoreboardType": 0, "AvailabilityScoreboardValue": 0',
                      '"AvailabilityScoreboardObjective": "sl_yami", "AvailabilityScoreboardType": 1, "AvailabilityScoreboardValue": %d' % score)
    D[did] = s

# ---------------- jugadores ----------------
# id de marcador sl_yami -> (cuenta, nombre de rol)
PJ = {1: ("Last_Chances", "SirCalus"), 2: ("Ushio84", "Ushio"), 3: ("Pinki_28", "Pinki"), 4: ("RZ_Vergil3", "Leon"),
      5: ("Roda33", "Arven Goldwyn"), 6: ("SenpaiAlchemist", "Alaric von Draken"), 7: ("JawiKunFF", "Jawi Roble"),
      8: ("erVeneCEO", "Valha Holheart"), 9: ("Maltasar3", "Buzarro")}
ROOT0 = 10450; ROOTS = [ROOT0] + [ROOT0 + i for i in range(1, 10)]; ROOT_FALLBACK = 10520
REGALO, TOROS, QUIEN, ANTI, HUB = 10460, 10461, 10462, 10463, 10464
FIN0 = 10500
QID = list(range(126, 134))
BACK = [("◀ Volver con Yami", r, GRIS) for r in ROOTS]

SALUDO = {
 0: acc("Un hombre enorme, con el pelo negro recogido a lo bruto y un cigarro entre los dientes, te mira desde la sombra de la puerta. Lleva la capa de los Toros Negros hecha jirones y una katana apoyada en el hombro como quien lleva una escoba") + Y +
    "¿Eh? ¿Y tú quién eres, mocoso? No me suena tu cara... pero tu ki no está mal. Nada mal.\n\n"
    "§cFeliz Navidad.§r No me mires así. En las Islas de Hino también celebramos el fin de año: con sake, con peleas y con alguien que acaba durmiendo en el tejado. Normalmente yo.",
 1: acc("Yami está sentado sobre un barril, delante de una caja envuelta con un lazo rojo mal hecho. Al verte, apaga el cigarro contra la suela de la bota y se levanta despacio. Por primera vez desde que llegó a Eldoria, parece que estaba esperando a alguien") + Y +
    "Por fin. §6SirCalus.§r Llevo aquí plantado desde el amanecer, y te juro que he estado a punto de irme al retrete tres veces. §7Me he aguantado. Valórame eso.§r\n\n"
    "Te vi luchar en Valdoria. Te vi tumbar a «La Mano» y ponerte a la derecha del Emperador sin que te temblara el pulso. Y te voy a decir una cosa que no le digo a cualquiera: §6tienes un ki que brilla como el sol a mediodía§r... y lo escondes como si te diera vergüenza. §7No preguntaré de dónde viene esa luz. Cada uno guarda sus secretos, y yo no soy de los que hablan.§r\n\n"
    "§c¡Feliz Navidad, SirCalus!§r Alguien que te aprecia mucho me pidió que este año el regalo fuera yo. §7Así que aquí me tienes. No me devuelvas, que no acepto reclamaciones.",
 2: acc("Yami levanta una ceja al verte llegar. Se saca el cigarro de la boca") + Y +
    "Vaya, vaya. La famosa §dUshio§r. ¿Sabes que la cola de pretendientes que tienes empieza en el Gremio y termina en el puerto? He visto a un poeta llorar en la nieve, a un mayordomo planchar flores y a un medio demonio con orejas de perro gruñirle a una puerta. §7Por ti.§r\n\n"
    "Tranquila, yo no vengo a cortejarte. Soy demasiado vago para eso. §cFeliz Navidad, elfa.§r Yo vengo a otra cosa: a enseñarte que no necesitas a ninguno de ellos para ser la más fuerte de la sala.",
 3: acc("Yami te mira de arriba abajo, como si midiera algo que no se ve") + Y +
    "§dPinki§r. Nombre de dulce de feria... y un ki que parece una tormenta metida en un frasco. Me gusta. La gente que subestima a los que parecen pequeños suele acabar con la cara en el suelo.\n\n"
    "§cFeliz Navidad, Pinki.§r Aquí no hay galletas ni villancicos. Hay algo mejor: un camino que te hará temible.",
 4: acc("Yami ladea la cabeza. Huele el aire como un perro viejo") + Y +
    "§7Pólvora, sangre seca y cansancio.§r Tú eres §bLeon§r, el forastero que sobrevivió a cosas que no deberían existir. Tú y yo tenemos eso en común, agente: a los dos nos tocó sobrevivir sin que nadie nos preguntara si queríamos.\n\n"
    "§cFeliz Navidad, Leon.§r Guárdate las frases ingeniosas para luego. Hoy te traigo algo que ninguna bala puede hacer: cortar la magia.",
 5: acc("Yami se cuadra a medias, con la desgana de quien odia las ceremonias") + Y +
    "§6Gran Maestre Arven Goldwyn.§r Otro capitán con más papeleo que horas de sueño. Te compadezco. Yo uso los informes del Rey Mago para encender cigarros.\n\n"
    "§cFeliz Navidad, Maestre.§r Diriges a los aventureros de Valdoria; yo dirijo a los desechos de Eldoria. Al final es lo mismo: gente rota que alguien tiene que creerse antes de que se lo crean ellos.",
 6: acc("Yami se queda muy quieto. El cigarro se le cae de la boca. Tarda un segundo de más en recogerlo") + Y +
    "Tú... §5Alaric von Draken§r. Qué raro. Leo el ki de todo el mundo, y el tuyo es como §5mirar el cielo entero de golpe§r. Da igual. §7Me da igual lo que seas.§r Aquí abajo, para mí, eres un mocoso más con una cara demasiado seria.\n\n"
    "§cFeliz Navidad, lord.§r Y no me mires como si fueras a fulminarme. No funcionaría. §7...Creo.",
 7: acc("Yami te señala con la katana envainada, sin malicia") + Y +
    "§aJawi Roble§r. Con ese nombre deberías ser duro como un tronco. Vamos a comprobarlo.\n\n§cFeliz Navidad.§r Mi regalo no se envuelve: se suda.",
 8: acc("Yami asiente despacio, con algo parecido al respeto") + Y +
    "§bValha Holheart§r. Tienes la mirada de alguien que ya ha perdido algo. Eso no es debilidad: es el principio de la fuerza de verdad.\n\n§cFeliz Navidad.§r Siéntate. O no. Pero escucha.",
 9: acc("Yami sonríe de lado, divertido") + Y +
    "§6Buzarro§r. Tienes pinta de meterte en líos por diversión. Perfecto: eres medio Toro Negro sin saberlo.\n\n§cFeliz Navidad, alborotador.§r Hoy el lío te lo traigo yo.",
}
MENU = ("\n\n" + acc("Echa una bocanada de humo hacia el cielo gris") + Y +
        "Te traigo un regalo de Navidad. No es oro. No es una espada. §4Es un camino§r: el de la §lAntimagia§r. El poder que nace de no tener poder. El que corta hechizos como si fueran papel mojado.\n\n§7¿Qué quieres saber primero?")
def root_opts():
    return [("🎁 ¿Cuál es mi regalo de Navidad?", REGALO, ORO), ("⚔ Entrenamiento del Toro Negro (misiones)", HUB, ROJO),
            ("🐂 ¿Qué son los Toros Negros?", TOROS, BLANCO), ("🚬 ¿Quién eres tú, capitán?", QUIEN, BLANCO),
            ("⚫ ¿Qué es la Antimagia?", ANTI, MORADO), ("Me largo, capitán.", -1, GRIS)]
for i, r in enumerate(ROOTS):
    nom = "Yami Sukehiro" if i == 0 else "Yami · Feliz Navidad, " + PJ[i][1]
    dlg(r, nom, SALUDO[i] + MENU, root_opts(), fx="raiz_sircalus" if i == 1 else "raiz", score=i, sound="minecraft:block.bell.use")
dlg(ROOT_FALLBACK, "Yami Sukehiro", SALUDO[0] + MENU, root_opts(), fx="raiz", sound="minecraft:block.bell.use")

# ---------------- lore ----------------
dlg(REGALO, "Yami: Tu regalo",
    acc("Te pone una mano pesada como un yunque sobre el hombro") + Y +
    "Escucha bien, que no me gusta repetirme. Hace años conocí a un crío que nació §lsin una gota de maná§r. En un mundo donde todo el mundo hace magia, él no podía ni encender una vela. Se reían de él. Lo llamaban basura.\n\n"
    "Y aun así, un día, un grimorio viejo y mugriento lo eligió. §4Un grimorio de cinco hojas.§r La quinta hoja es la de los demonios. Dentro dormía uno que no tenía magia... §ltenía lo contrario.§r\n\n"
    "Ese crío hoy corta hechizos de reyes con una espada oxidada. §7Y nunca, jamás, se rindió.§r\n\n"
    "Mi regalo es ese camino. §cOcho lecciones.§r Cada una te costará sudor, sangre y alguna noche sin dormir. Cada una te dará un poder antimágico. Y cuando termines... §6lo tendrás todo§r: los ocho hechizos, las tres espadas demoníacas y tu propio grimorio despertado.\n\n"
    "§7No te lo regalo porque seas especial. Te lo regalo para que descubras que lo eres.",
    [("⚔ Acepto el regalo. Quiero entrenar.", HUB, ROJO)] + BACK, fx="regalo")
dlg(TOROS, "Yami: Los Toros Negros",
    acc("Señala con el pulgar una fortaleza torcida al otro lado del valle, con la mitad del tejado en llamas y alguien gritando dentro") + Y +
    "Esa es nuestra casa: §4la Guarida del Toro§r. Los Toros Negros somos la orden de Eldoria que nadie quiere. La Corona nos tolera porque hacemos los trabajos sucios. La Catedral dice que somos herejes. La Alta Concordia nos mira como si fuéramos una mancha en el suelo.\n\n"
    "§7Y tienen razón.§r Somos ladrones arrepentidos, nobles repudiados, bichos raros, gente sin magia y gente con demasiada. §lLos desechos de Eldoria.§r\n\n"
    "Pero te diré algo: cuando la Fractura sacuda Valdoria, cuando el Cónclave vuelva a mirar hacia abajo... §cno serán los bonitos los que se queden en primera línea. Seremos nosotros.§r\n\n"
    "§7Aquí no importa de dónde vienes. Importa si te levantas cuando te tumban.",
    [("¿Y tú cómo acabaste de capitán?", QUIEN, BLANCO), ("⚫ Háblame de la Antimagia", ANTI, MORADO)] + BACK, fx="toros")
dlg(QUIEN, "Yami: El forastero de Hino",
    acc("Se rasca la nuca, incómodo. No le gusta hablar de sí mismo") + Y +
    "Nací en las §6Islas de Hino§r, al otro lado del Mar de las Brumas, donde sale el sol antes que en ningún sitio. Un día me subí a pescar en una barca, me quedé dormido... y desperté en una playa de Eldoria. §7Sin dinero, sin idioma y con resaca.§r\n\n"
    "Aquí me miraban raro. Un extranjero con una espada curva y una magia que nadie entendía: §4la Magia de Oscuridad§r. Me ganaba la vida peleando en tabernas. Hasta que un capitán me vio tumbar a seis hombres y me dijo: «Supera tus límites, chaval». §7Me ofreció un plato de arroz y una capa. Nunca me había dado nadie nada.§r\n\n"
    "Ahora la capa es mía. Y la orden también. §cY no pienso dejar a ninguno de los míos atrás. Jamás.§r\n\n"
    "§7Ah, y otra cosa: leo el ki. El aire que rodea a cada persona. Sé cuándo mientes, cuándo tienes miedo... y cuándo tienes que ir al baño. §4No me mientas.",
    [("🐂 ¿Qué son los Toros Negros?", TOROS, BLANCO)] + BACK, fx="quien")
dlg(ANTI, "Yami: La Antimagia",
    acc("Desenvaina un palmo de la katana. La hoja no refleja la luz: se la traga") + Y +
    "En Eldoria todo funciona con éter. La Torre lo estudia, la Catedral lo bendice, la Concordia te cobra una licencia por usarlo. §7Hasta los hechizos de los niños tienen precio.§r\n\n"
    "§4La Antimagia§r es la grieta en todo eso. No es magia: es su ausencia hecha filo. Corta conjuros, deshace barreras, apaga encantamientos. §lNingún mago puede hacer nada contra ella con su magia.§r\n\n"
    "Por eso el Gran Canciller Vaelen Thorne no la registrará nunca. Y por eso la Catedral la llama obra de demonios. §7Y no se equivocan del todo: viene de los demonios de la quinta hoja.§r\n\n"
    "Pero un poder no es bueno ni malo. Lo es quien lo empuña. §cY yo voy a asegurarme de que quien la empuñe tenga el corazón en su sitio.",
    [("⚔ Quiero aprenderla.", HUB, ROJO), ("🎁 ¿Y mi regalo?", REGALO, ORO)] + BACK, fx="antimagia")

# ---------------- misiones ----------------
ESP = {"anti_magic_slash": ("Tajo Antimagia", 5), "summon_demon_slayer": ("Invocar: Matademonios", 1), "black_ward": ("Égida Negra", 5),
       "sword_call": ("Llamada de las Espadas", 1), "summon_demon_dweller": ("Invocar: Morademonios", 1), "black_mantle": ("Manto Negro", 1),
       "summon_demon_destroyer": ("Invocar: Destructor de Demonios", 1), "demonic_assimilation": ("Asimilación Demoníaca", 1)}
ESPADAS = {"demon_slayer_sword": ("Matademonios", "La primera espada. Gruesa, pesada, honesta."),
           "demon_dweller_sword": ("Morademonios", "Absorbe la magia que corta y la devuelve."),
           "demon_destroyer_sword": ("Destructor de Demonios", "Una hoja hecha para lo que no debería existir.")}
# (titulo, tipo, texto mision, objetivos, oferta, completado, recompensa_hechizo, espada, xp)
M = [
 ("La Novatada", 2, "Supera la prueba de entrada de Yami: abate a 20 zombis, 20 esqueletos y 10 creepers.",
  [("Zombie", 20), ("Skeleton", 20), ("Creeper", 10)],
  acc("Yami tira el cigarro al suelo y lo pisa") + Y + "Primera lección: §lsobrevivir§r. Cuando yo entré en la orden, el capitán anterior me tiró al mar para ver si sabía nadar. §7No sabía.§r\n\n"
  "Tú lo tienes fácil. Sal ahí fuera y tumba a §e20 zombis, 20 esqueletos y 10 creepers§r. Sin llorar. Si vuelves vivo, el grimorio te elegirá. Si no... §7bueno, te haré un funeral bonito.",
  acc("Yami asiente una sola vez. De debajo de la capa saca un libro negro, con un trébol de cinco hojas grabado. El libro tiembla en sus manos... y salta solo hacia ti") + Y +
  "¿Lo ves? Te ha elegido. §4El Grimorio de Cinco Hojas§r. Ya eres un §lToro Negro§r, te guste o no.\n\n§6✦ Has recibido el Grimorio de Cinco Hojas y el pergamino de Tajo Antimagia.§r",
  "anti_magic_slash", None, 1000),
 ("La despensa vacía", 0, "Lleva a Yami 32 filetes cocinados, 16 panes y 8 botellas de miel para reponer la despensa de la Guarida del Toro.",
  [("minecraft:cooked_beef", 32), ("minecraft:bread", 16), ("minecraft:honey_bottle", 8)],
  acc("Se oye un estruendo en la Guarida. Alguien grita «¡Era mi pastel!». Yami suspira") + Y + "Segunda lección: §lla fuerza sale del estómago§r. La espada antimágica pesa como un ancla, y no se levanta con hechizos: se levanta con músculo. Y el músculo se hace con carne.\n\n"
  "Nuestra cocinera, una enana que come por diez, se ha zampado las provisiones de un mes. Tráeme §e32 filetes cocinados, 16 panes y 8 botellas de miel§r. §7La miel es para ella. Si no, nos come a nosotros.",
  acc("Yami muerde un filete, mastica despacio y, sin decir nada, te lanza una espada enorme y oxidada. Te dobla las rodillas al cogerla") + Y +
  "§lMatademonios.§r Pesa, ¿eh? Así pesa la responsabilidad. Si consigues levantarla todos los días, un día no pesará nada.\n\n§6✦ Has recibido la espada Matademonios y el pergamino Invocar: Matademonios.§r",
  "summon_demon_slayer", "demon_slayer_sword", 1200),
 ("Brujas de salón", 2, "Acaba con las brujas que trafican pociones prohibidas en las afueras de Valdoria: abate a 6 brujas y a 20 arañas.",
  [("Witch", 6), ("Spider", 20)],
  acc("Escupe al suelo con desprecio") + Y + "En las afueras hay §5brujas§r que venden pociones prohibidas a los niños de la ciudad baja. La Concordia no hace nada porque pagan su tasa. §cYo sí hago algo.§r\n\n"
  "Abate a §e6 brujas§r y a §e20 arañas§r de las que crían en sus cuevas. Y aprende esto: la magia de los demás no te tiene que tocar. §7Tú decides qué entra y qué no.",
  acc("Yami traza un círculo negro en el aire con la vaina. La oscuridad se queda flotando, como un escudo de humo") + Y +
  "§lÉgida Negra.§r Ningún hechizo pasa a través de ti si tú no quieres. Ni de brujas, ni de magos con licencia, ni de reyes.\n\n§6✦ Has recibido el pergamino de Égida Negra.§r",
  "black_ward", None, 1500),
 ("Lo que yace bajo el agua", 2, "Recupera las espadas hundidas en los templos del mar: abate a 20 ahogados y 5 guardianes.",
  [("Drowned", 20), ("Guardian", 5)],
  acc("Yami mira hacia el mar, muy serio por una vez") + Y + "Yo llegué a Eldoria por el agua. Y el agua se lo queda todo: barcos, hombres... §4y espadas§r. En los templos sumergidos hay hojas de antiguos cazadores de demonios que aún esperan a un dueño.\n\n"
  "Baja. Abate a §e20 ahogados§r y a §e5 guardianes§r. Cuando las espadas sientan tu ki, §7vendrán solas.",
  acc("Al terminar, sientes un tirón en el pecho. A lo lejos, algo metálico gira en el aire y vuelve hacia ti como un perro fiel") + Y +
  "¿Lo notas? §lLlamada de las Espadas.§r Las espadas acuden a quien no las suelta nunca. §7Igual que la gente.\n\n§6✦ Has recibido el pergamino de Llamada de las Espadas.§r",
  "sword_call", None, 1800),
 ("El precio del Morador", 0, "Lleva a Yami 12 obsidianas, 6 diamantes y 16 perlas de ender para forjar el sello de la segunda espada.",
  [("minecraft:obsidian", 12), ("minecraft:diamond", 6), ("minecraft:ender_pearl", 16)],
  acc("Yami saca un mapa arrugado de un herrero de Hino, lleno de manchas de sake") + Y + "La segunda espada, el §lMorademonios§r, no se encuentra: §4se forja§r. Y la forja de un sello antimágico necesita materiales que aguanten lo que va a contener.\n\n"
  "Tráeme §e12 obsidianas, 6 diamantes y 16 perlas de ender§r. §7Sí, es caro. Los demonios no aceptan rebajas.",
  acc("Durante una noche entera se oye el martillo en la Guarida. Al amanecer, Yami sale con los brazos negros de hollín y una hoja fina como una hoja de bambú") + Y +
  "§lMorademonios.§r Se traga la magia que corta y te la devuelve. Úsala con cabeza, que no es un juguete.\n\n§6✦ Has recibido la espada Morademonios y el pergamino Invocar: Morademonios.§r",
  "summon_demon_dweller", "demon_dweller_sword", 2200),
 ("La Noche Sin Fondo", 2, "Entrena tu percepción en la oscuridad: abate a 25 endermans.",
  [("Enderman", 25)],
  acc("Yami se ríe por lo bajo") + Y + "Los §5endermans§r son como los magos de la Concordia: altos, raros, desaparecen cuando les conviene y se ofenden si los miras. §7Perfectos para entrenar.§r\n\n"
  "Abate a §e25§r. Tienes que aprender a leer dónde va a aparecer el enemigo antes de que aparezca. §lEso es el ki.§r Sin él, la antimagia es solo un palo.",
  acc("La oscuridad que rodea a Yami se derrama sobre ti como una capa líquida. No pesa. Te abraza") + Y +
  "§lManto Negro.§r La antimagia ya no está solo en tu espada: está en tu piel. Ahora eres más rápido, más duro... §7y un poco más aterrador.\n\n§6✦ Has recibido el pergamino de Manto Negro.§r",
  "black_mantle", None, 2600),
 ("Las Puertas del Infierno", 2, "Cruza el portal al Infierno que abrió el aprendiz de la Torre y abate a 15 blazes, 10 esqueletos wither y 3 piglins brutos.",
  [("Blaze", 15), ("Wither Skeleton", 10), ("Piglin Brute", 3)],
  acc("Por primera vez, Yami no sonríe") + Y + "¿Te acuerdas del aprendiz de la Torre que inundó una sala y §4abrió un portal al Infierno§r? Geralt y Sakarla lo custodian, pero lo que sale de ahí cada vez es más fuerte.\n\n"
  "Entra. Abate a §e15 blazes, 10 esqueletos wither y 3 piglins brutos§r. Ahí abajo es donde se forjó la tercera espada. §cY no vuelvas sin ella.",
  acc("Vuelves con la armadura ennegrecida y el pelo oliendo a azufre. Yami te espera con una hoja colosal clavada en el suelo a su lado") + Y +
  "§lDestructor de Demonios.§r La espada de los que bajan al Infierno y vuelven. Ya no eres un novato, mocoso. §7Ya eres de los míos de verdad.\n\n§6✦ Has recibido la espada Destructor de Demonios y el pergamino Invocar: Destructor de Demonios.§r",
  "summon_demon_destroyer", "demon_destroyer_sword", 3200),
 ("Más allá del límite", 2, "La prueba final del Toro Negro: abate al Guardián (Warden) de las ciudades antiguas y al Wither.",
  [("Warden", 1), ("Wither", 1)],
  acc("Yami apaga el cigarro. Se pone en pie. Su ki llena el claro como una ola negra") + Y + "Última lección. La única que importa.\n\n"
  "Hay dos criaturas en Eldoria contra las que la magia no sirve de nada: §4el Guardián§r, que no ve pero lo siente todo, y §4el Wither§r, que se come la vida de lo que toca. §lAbátelos a los dos.§r\n\n"
  "Vas a tener miedo. Vas a pensar que no puedes. Y en ese momento, justo ahí... §c§lsupera tus límites. Aquí y ahora.",
  acc("Cuando vuelves, Yami no dice nada. Te mira mucho rato. Luego, muy despacio, se quita la capa de los Toros Negros y te la pone sobre los hombros") + Y +
  "§lAsimilación Demoníaca.§r El demonio de tu grimorio ya no es tu enemigo: es tu compañero. Y el grimorio... §4ha despertado§r.\n\n"
  "§6✦ Has recibido el pergamino de Asimilación Demoníaca y el Grimorio de Cinco Hojas despertado, con los ocho hechizos.§r\n\n§e§lHabla con Yami. Tiene algo que decirte.",
  "demonic_assimilation", None, 5000),
]
ROMANO = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
HUB_OPTS = []
for k, (tit, tipo, txt, obj, oferta, completado, hech, espada, xp) in enumerate(M):
    q = QID[k]; ofr = 10470 + 2 * k; acp = ofr + 1; est = 10490 + k
    nombre = "Toros Negros %s: %s" % (ROMANO[k], tit)
    avq = [(CANSTART, q)] + ([(AFTER, QID[k - 1])] if k else [])
    dlg(ofr, "Yami: " + tit, oferta + "\n\n§8Lección %d de 8 · Recompensa: §6%s§8%s" % (k + 1, ESP[hech][0], (" + espada " + ESPADAS[espada][0]) if espada else ""),
        [("⚔ Acepto la lección.", acp, ROJO), ("◀ Todavía no", HUB, GRIS)], fx="oferta", avq=avq)
    dlg(acp, "Misión aceptada: " + tit, acc("Yami te da una palmada en la espalda que casi te tira al suelo") + Y + "¡Así me gusta! §c¡Supera tus límites!§r\n\n§e§lMisión aceptada:§r " + nombre + "\n§7" + txt,
        [("¡A por ello!", -1, ROJO)], fx="acepta", quest=q, avq=[(CANSTART, q)])
    dlg(est, "Yami: " + tit + " (en curso)", acc("Yami te huele el ki y frunce el ceño") + Y + "Todavía no has terminado, mocoso. §7Lo noto.§r\n\n§e" + nombre + "§r\n§7" + txt + "\n\n§7Cuando lo tengas, vuelve y háblame.",
        [("◀ Volver", HUB, GRIS)], fx="estado", avq=[(ACTIVE, q)])
    HUB_OPTS += [("⚔ Lección %d: %s" % (k + 1, tit), ofr, ROJO), ("⏳ Lección %d: %s (en curso)" % (k + 1, tit), est, ORO)]
    items = [item(i, iid, n) for i, (iid, n) in enumerate(obj)] if tipo == 0 else None
    kills = obj if tipo == 2 else None
    s = quest(q, nombre, tipo, txt, completado, [], xp, completer="Yami Sukehiro", completion=0,
              nextq=QID[k + 1] if k < 7 else -1, items=items, kills=kills)
    Q[q] = s  # premios: sexyland_premios.js (questTurnIn); QuestCommand falla con LuckPerms

# ---------------- final (la felicitacion) ----------------
NUCLEO_A = (acc("Yami se sienta en el suelo, a tu lado. Enciende un cigarro, pero no se lo fuma. Solo mira el humo subir") + Y +
    "¿Sabes cuántos han empezado este camino? Unos cuantos. ¿Sabes cuántos lo han terminado? §lTú.§r\n\n")
NUCLEO_B = ("\n\n" + acc("Se le quiebra la voz un instante. Carraspea, como si fuera culpa del humo") + Y +
    "El mundo te va a decir muchas veces que no puedes. Que no tienes talento, que no tienes magia, que no eres suficiente. §7El mundo se equivoca mucho, mocoso. Lo he visto equivocarse conmigo.§r\n\n"
    "Te hice pasar por el infierno. Literalmente. Y cada vez que caíste, te levantaste. No porque fueras el más fuerte, sino porque §lno sabías rendirte§r. §6Eso no se enseña. Eso ya lo traías tú.§r\n\n"
    "A partir de hoy eres un §4Toro Negro§r. Para siempre. Da igual lo que pase, da igual a quién falles o quién te falle: §cen esta casa siempre tendrás un sitio en la mesa§r. Aunque la mesa esté rota y alguien se haya comido el postre.\n\n"
    + acc("Te pone la mano en la cabeza, como se hace con un hermano pequeño") + Y +
    "Y cuando llegue el día en que estés sin fuerzas, de rodillas, con todo perdido... acuérdate de este viejo extranjero que se quedó dormido en una barca.\n\n"
    "§4§l¡Supera tus límites! ¡Aquí y ahora!§r\n\n"
    "§7...Y cuando los hayas superado, búscate unos nuevos. Feliz Navidad. Estoy orgulloso de ti.")
FINAL = {
 0: "No sé mucho de ti. Pero sé lo que he visto estos días: alguien que llegaba cansado y se iba con más ganas. §7Eso dice más de una persona que cualquier apellido.",
 1: "§6SirCalus.§r Cuando alguien me dijo que el regalo de Navidad para ti tenía que ser yo, pensé: «¿Para ese? Si ya lo tiene todo. Ya tumbó a La Mano, ya está al lado del Emperador». §7Qué idiota fui.§r\n\n"
    "Porque en estos días he leído tu ki como nadie lo ha leído. Y he visto lo que escondes debajo de esa luz que brilla como el sol: §lel peso§r. El peso de cargar con todos. De ser el que siempre aguanta, el que nunca puede caerse porque detrás hay gente que depende de él. §cEse peso no se ve, pero se nota. Yo lo noto.§r\n\n"
    "Así que escúchame bien, porque esto solo lo voy a decir una vez: §6no tienes que cargar con todo tú solo.§r Para eso estamos los demás. Para eso existe una familia, aunque sea una familia de desechos como la mía.",
 2: "§dUshio.§r Media Eldoria te escribe poemas y te trae flores. Y está bien. Pero yo quería que tuvieras algo que nadie te pudiera regalar: §lla certeza de que no necesitas que nadie te salve.§r\n\n"
    "Has cortado hechizos, has bajado al Infierno y has vuelto con una sonrisa. §7Ningún pretendiente ha hecho eso por ti. Lo has hecho tú.",
 3: "§dPinki.§r Te dije que la gente que subestima a los pequeños acaba con la cara en el suelo. §7Lo que no te dije es que la primera persona que te subestimaba eras tú.§r\n\n"
    "Ya no. Ahora ya sabes lo que hay dentro de ese frasco: §luna tormenta que no cabe en ningún sitio.",
 4: "§bLeon.§r Has sobrevivido a pesadillas que ni yo imagino. Y por eso te cuesta confiar, bajar la guardia, quedarte en un sitio. §7Lo entiendo. A mí también me pasó.§r\n\n"
    "Pero sobrevivir no es lo mismo que vivir, agente. Aquí ya no tienes que sobrevivir solo. §lAquí puedes quedarte.",
 5: "§6Maestre Arven.§r Tú pasas los días creyendo en otros. Firmando acreditaciones, enviando aventureros, esperando que vuelvan. §7¿Quién cree en ti, Maestre?§r\n\n"
    "Yo. Hoy, yo. §lHas terminado lo que muchos de tus aventureros no terminarían. Que nunca se te olvide.",
 6: "§5Alaric.§r Sé que lo que hay detrás de tus ojos es más grande que este mundo. §7Y aun así has bajado aquí, has sudado, has caído y te has levantado como cualquiera de nosotros.§r\n\n"
    "Eso es lo que te hace grande de verdad. §lNo el poder que tienes. Lo que eliges hacer con él.",
 7: "§aJawi.§r Te dije que con ese nombre tenías que ser duro como un roble. §7Me quedé corto.§r Un roble aguanta tormentas. §lTú las has atravesado.",
 8: "§bValha.§r Te dije que habías perdido algo. Hoy has ganado algo que nadie te podrá quitar: §lsaber de qué estás hecha cuando todo arde.",
 9: "§6Buzarro.§r Te dije que eras medio Toro Negro sin saberlo. §7Me equivoqué:§r §leres un Toro Negro entero. De los que dan dolores de cabeza y salvan el día.",
}
for i in range(10):
    dlg(FIN0 + i, "Yami: Estoy orgulloso de ti", NUCLEO_A + FINAL[i] + NUCLEO_B, [("🐂 Gracias, capitán.", -1, ROJO)] + BACK, fx="final", avq=[(AFTER, QID[-1])], score=i)
    HUB_OPTS.append(("🏆 Las palabras del capitán", FIN0 + i, ORO))

dlg(HUB, "Entrenamiento del Toro Negro",
    acc("Yami clava la katana en el suelo y se apoya en ella como en un bastón") + Y +
    "Ocho lecciones. Ocho hechizos de antimagia, tres espadas demoníacas y un grimorio que despertar. §7Ni una más, ni una menos.§r\n\n"
    "§8I La Novatada · II La despensa vacía · III Brujas de salón · IV Lo que yace bajo el agua · V El precio del Morador · VI La Noche Sin Fondo · VII Las Puertas del Infierno · VIII Más allá del límite§r\n\n"
    "§7Las lecciones se hacen en orden y una sola vez. Cuando termines una, vuelve a hablarme y te daré la recompensa.",
    HUB_OPTS + BACK + [("Me largo, capitán.", -1, GRIS)], fx="hub")

# ---------------- funciones ----------------
def snd(s, v=0.7, p=1.0): return "playsound %s master @s ~ ~ ~ %s %s" % (s, v, p)
def mus(t): return ["stopsound @s record", "playsound sexyland:%s record @s ~ ~ ~ 0.8 1" % t]
def part(p, dy, d, sp, n): return "particle %s ~ ~%s ~ %s %s %s %s %d normal @a" % (p, dy, d, d * 0.7, d, sp, n)
def fw(colors, fade, tipo=1, dx=0, dz=0):
    return ('summon minecraft:firework_rocket ~%s ~1 ~%s {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:%db,Flicker:1b,Trail:1b,Colors:[I;%s],FadeColors:[I;%s]}]}}}}'
            % (dx, dz, tipo, ",".join(map(str, colors)), ",".join(map(str, fade))))
TITLE_NAV = ['title @s times 10 70 20',
             'title @s subtitle {"text":"— Yami Sukehiro, Capitán de los Toros Negros —","color":"gray","italic":true}',
             'title @s title [{"text":"¡Feliz Navidad, ","color":"red","bold":true},{"selector":"@s","color":"gold","bold":true},{"text":"!","color":"red","bold":true}]']
F["raiz"] = mus("pueblo.hogar_del_gremio") + TITLE_NAV + [snd("minecraft:block.bell.use", 0.6, 0.8), snd("minecraft:entity.ravager.ambient", 0.4, 0.7),
    part("minecraft:snowflake", 3, 2.5, 0.01, 90), part("minecraft:campfire_cosy_smoke", 1.8, 0.4, 0.01, 6), part("minecraft:squid_ink", 1, 0.8, 0.02, 25)]
F["raiz_sircalus"] = mus("bardo.oda_a_la_alegria") + TITLE_NAV + [snd("minecraft:block.bell.use", 0.7, 0.8), snd("minecraft:ui.toast.challenge_complete", 0.6, 1.0),
    part("minecraft:snowflake", 3, 2.5, 0.01, 120), part("minecraft:end_rod", 1.5, 1.2, 0.03, 40), part("minecraft:heart", 2, 0.8, 0, 8),
    fw([16711680, 16766720], [16777215], 1, 2, 0), fw([1973790, 16711680], [16766720], 4, -2, 1), fw([65280, 16711680], [16777215], 2, 0, -2)]
F["regalo"] = mus("mision.secreto_descubierto") + [snd("minecraft:item.book.page_turn", 0.8, 0.6), snd("minecraft:block.respawn_anchor.charge", 0.4, 0.6),
    part("minecraft:squid_ink", 1.2, 1.0, 0.03, 50), part("minecraft:enchant", 1.5, 1.2, 0.5, 60), part("minecraft:snowflake", 3, 2, 0.01, 50)]
F["toros"] = mus("bardo.marinero_borracho") + [snd("minecraft:entity.ravager.roar", 0.35, 0.8), part("minecraft:large_smoke", 1.5, 1.2, 0.02, 25), part("minecraft:flame", 1, 1.0, 0.01, 20)]
F["quien"] = mus("bardo.balada_del_viajero") + [snd("minecraft:ambient.underwater.loop.additions", 0.6, 1), part("minecraft:campfire_cosy_smoke", 2, 0.3, 0.01, 8), part("minecraft:splash", 0.5, 1.5, 0.1, 40)]
F["antimagia"] = mus("valyria.eco_de_la_cripta") + [snd("minecraft:entity.wither.ambient", 0.35, 0.6), snd("minecraft:block.beacon.deactivate", 0.6, 0.5),
    part("minecraft:squid_ink", 1.2, 1.2, 0.05, 80), part("minecraft:reverse_portal", 1.2, 1, 0.05, 60), part("minecraft:sculk_soul", 1, 1, 0.02, 15)]
F["hub"] = mus("arena.antesala") + [snd("minecraft:item.armor.equip_netherite", 0.7, 0.8), part("minecraft:squid_ink", 1, 0.6, 0.02, 20), part("minecraft:crit", 1.2, 0.8, 0.3, 25)]
F["oferta"] = [snd("minecraft:block.anvil.land", 0.3, 0.7), part("minecraft:smoke", 1.2, 0.6, 0.02, 15)]
F["acepta"] = mus("mision.mision_aceptada") + [snd("minecraft:entity.player.attack.sweep", 0.8, 0.8), snd("minecraft:item.trident.thunder", 0.25, 1.4),
    'title @s actionbar {"text":"¡Supera tus límites! ¡Aquí y ahora!","color":"dark_red","bold":true}',
    part("minecraft:sweep_attack", 1, 1, 0, 8), part("minecraft:squid_ink", 1, 1, 0.05, 40), part("minecraft:crit", 1, 1, 0.5, 30)]
F["estado"] = [snd("minecraft:entity.villager.no", 0.4, 0.6), part("minecraft:campfire_cosy_smoke", 2, 0.3, 0.01, 4)]
F["final"] = mus("bardo.oda_a_la_alegria") + [
    'title @s times 15 100 30', 'title @s subtitle {"text":"Aquí y ahora.","color":"gold","italic":true}',
    'title @s title {"text":"¡SUPERA TUS LÍMITES!","color":"dark_red","bold":true}',
    snd("minecraft:item.totem.use", 0.6, 1.0), snd("minecraft:ui.toast.challenge_complete", 0.8, 1.0),
    part("minecraft:totem_of_undying", 1.5, 1.2, 0.4, 150), part("minecraft:squid_ink", 1, 1.4, 0.05, 80), part("minecraft:snowflake", 4, 3, 0.01, 150),
    fw([0, 11141120], [16711680], 1, 2, 2), fw([11141120, 0], [16766720], 4, -2, 2), fw([16766720], [11141120], 3, 2, -2), fw([0, 16711680], [16777215], 1, -2, -2)]

def scroll(sp, lvl):
    nom = ESP[sp][0]
    return ('give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"antimagic:%s",index:0,level:%d}]},'
            'sl_mision:1b,display:{Lore:[\'{"text":"Lección de Yami Sukehiro","color":"dark_red","italic":true}\']}} 1') % (sp, lvl)
def sword(sid):
    n, lore = ESPADAS[sid]
    return ('give @s antimagic:%s{sl_mision:1b,display:{Name:\'{"text":"%s","color":"dark_red","bold":true,"italic":false}\',Lore:[\'{"text":"%s","color":"gray","italic":true}\',\'{"text":"Regalo de Yami Sukehiro · Toros Negros","color":"dark_gray","italic":true}\']}} 1') % (sid, n, lore)
GRIM_LORE = 'Lore:[\'{"text":"El trébol de cinco hojas guarda un demonio.","color":"gray","italic":true}\',\'{"text":"Regalo de Yami Sukehiro · Toros Negros","color":"dark_gray","italic":true}\']'
GRIMORIO = 'give @s antimagic:five_leaf_grimoire{sl_mision:1b,"irons_spellbooks:spell_container":{spellWheel:1b,mustEquip:1b,maxSpells:8,data:[]},display:{Name:\'{"text":"Grimorio de Cinco Hojas","color":"dark_red","bold":true,"italic":false}\',%s}} 1' % GRIM_LORE
ORDEN = list(ESP)
GRIM_FULL = ('give @s antimagic:five_leaf_grimoire{sl_mision:1b,"irons_spellbooks:spell_container":{spellWheel:1b,mustEquip:1b,maxSpells:8,data:[%s]},'
             'display:{Name:\'{"text":"Grimorio de Cinco Hojas · Despertado","color":"dark_red","bold":true,"italic":false}\',%s},Enchantments:[{id:"minecraft:unbreaking",lvl:1s}]} 1') % (
    ",".join('{id:"antimagic:%s",index:%d,level:%d,locked:0b}' % (s, i, ESP[s][1]) for i, s in enumerate(ORDEN)), GRIM_LORE)
for k, (tit, tipo, txt, obj, oferta, completado, hech, espada, xp) in enumerate(M):
    L = []
    if k == 0: L += ["power grant @s sexyland:antimagia_conjuros", GRIMORIO]
    L.append(scroll(hech, ESP[hech][1]))
    if espada: L.append(sword(espada))
    L += mus("mision.mision_completada") + [
        'title @s times 10 60 20', 'title @s subtitle {"text":"%s","color":"gold"}' % ESP[hech][0],
        'title @s title {"text":"✦ Lección %d superada ✦","color":"dark_red","bold":true}' % (k + 1),
        snd("minecraft:entity.lightning_bolt.thunder", 0.25, 1.3), snd("minecraft:block.respawn_anchor.set_spawn", 0.6, 0.8),
        part("minecraft:squid_ink", 1, 1.2, 0.05, 70), part("minecraft:sweep_attack", 1, 1.2, 0, 10), part("minecraft:soul_fire_flame", 0.5, 1.2, 0.02, 40)]
    if k == 7:
        L += [GRIM_FULL, "tag @s add sl_toro_negro", fw([0, 11141120], [16766720], 1, 1, 1), fw([11141120], [0], 4, -1, -1),
              'tellraw @a ["",{"text":"🐂 ","color":"dark_red"},{"selector":"@s","color":"gold","bold":true},{"text":" ha superado las ocho lecciones de Yami Sukehiro y es ya un ","color":"gray"},{"text":"Toro Negro","color":"dark_red","bold":true},{"text":". ¡Supera tus límites!","color":"gray","italic":true}]']
    F["premio_%d" % (k + 1)] = L

LINES = ["§7*da una calada larga al cigarro*", "¡Supera tus límites! §4¡Aquí y ahora!", "§7*se rasca la barriga y bosteza*",
         "Salía del baño. Un combate a muerte, te lo juro.", "§cFeliz Navidad, mocosos.", "Leo tu ki. No me mientas.",
         "La suerte no existe. Existe el ki.", "§7*mira hacia la Guarida: algo explota*", "En Hino el sake es mejor. Y más barato.",
         "Los Toros Negros no dejan a nadie atrás.", "§4Si te cuesta, es que estás creciendo.", "§7*hace girar la katana envainada como un bastón*"]

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in Q.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in F.items(): open(f"{O}/functions/{k}.mcfunction", "w", encoding="utf-8").write("\n".join(v) + "\n")

def q_(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
opts = []
for slot, i in enumerate(range(1, 10)):
    opts.append('{DialogSlot:%d,NPCDialog:{OptionType:1,Title:"Yami Sukehiro",Dialog:%d,DialogCommand:"",DialogColor:11141120}}' % (slot, ROOTS[i]))
opts.append('{DialogSlot:9,NPCDialog:{OptionType:1,Title:"Yami Sukehiro",Dialog:%d,DialogCommand:"",DialogColor:11141120}}' % ROOT0)
opts.append('{DialogSlot:10,NPCDialog:{OptionType:1,Title:"Yami Sukehiro",Dialog:%d,DialogCommand:"",DialogColor:11141120}}' % ROOT_FALLBACK)
def av(quests):
    qs = quests + [(0, -1)] * 4; names = ["AvailabilityQuest", "AvailabilityQuest2", "AvailabilityQuest3", "AvailabilityQuest4"]
    parts = ["%s:%d,%sId:%d" % (n, t, n, i) for n, (t, i) in zip(names, qs)]
    for n in ["AvailabilityDialog", "AvailabilityDialog2", "AvailabilityDialog3", "AvailabilityDialog4"]: parts.append("%s:0,%sId:-1" % (n, n))
    parts += ['AvailabilityScoreboardObjective:""', "AvailabilityScoreboardType:1", "AvailabilityScoreboardValue:1",
              'AvailabilityScoreboard2Objective:""', "AvailabilityScoreboard2Type:1", "AvailabilityScoreboard2Value:1",
              "AvailabilityFaction:0,AvailabilityFactionId:-1,AvailabilityFactionStance:0,AvailabilityFaction2:0,AvailabilityFaction2Id:-1,AvailabilityFaction2Stance:0",
              "AvailabilityDayTime:0,AvailabilityMinPlayerLevel:0,ModRev:18"]
    return "{" + ",".join(parts) + "}"
marks = ",".join("{type:6,color:16766720,availability:%s}" % av([(CANSTART, QID[k])] + ([(AFTER, QID[k - 1])] if k else [])) for k in range(8))
cmd = ('data merge entity %s {NPCDialogOptions:[%s],NpcLines:{Lines:[%s]},SkinUrl:"https://raw.githubusercontent.com/SenpaiAlchemist/sexyland-skins/sexy/skins/yami_sukehiro.png",'
       'ScriptEnabled:1b,Scripts:[{Console:[],ScriptList:[{Line:"sexyland_yami.js"}],Script:""}],ForgeData:{cnpcmarkdata:{marks:[%s]}}}') % (
    UUID, ",".join(opts), ",".join('{Song:"",Slot:%d,Line:%s}' % (i, q_(l)) for i, l in enumerate(LINES)), marks)
js_src = """// SexyLand: Yami Sukehiro. Marca al jugador en sl_yami (0 si no tiene) antes de elegir su dialogo personal.
function interact(e) {
    try { e.npc.executeCommand('scoreboard players add ' + e.player.getName() + ' sl_yami 0'); }
    catch (x) { java.lang.System.out.println('[SexyLand yami] ' + x); }
}
"""
open(O + "/sexyland_yami.js", "w", encoding="utf-8").write(js_src)
setup = ['scoreboard objectives add sl_yami dummy'] + ['scoreboard players set %s sl_yami %d' % (PJ[i][0], i) for i in range(1, 10)]
json.dump({"setup": setup, "npc": cmd}, open(O + "/cmds.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok dialogs", len(D), "quests", sorted(Q), "functions", len(F), "cmdlen", len(cmd))
