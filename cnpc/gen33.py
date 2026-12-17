# -*- coding: utf-8 -*-
# Aventureros del Gremio (VI): los pretendientes de Ushio la elfa (dialogos 10340-10399)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros6"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []
BASE = 10340
ROSA = 16733695

def npc(i, uuid, slug, nombre, sonido, intro, temas, despedida, encargo, lineas, titulo="Aventurero"):
    b = BASE + i * 10
    R, E = b, b + 7
    ops = [(t[0], b + 1 + k, t[1]) for k, t in enumerate(temas)]
    ops.append(("📜 ¿Tienes algún encargo para mí?", E, VERDE))
    ops.append((despedida, -1, GRIS))
    D[R] = dialog(R, nombre + " · Aventurero", intro, ops, sound=sonido)
    for k, t in enumerate(temas):
        did = b + 1 + k
        otros = [(o[0], b + 1 + j, o[1]) for j, o in enumerate(temas) if j != k]
        D[did] = dialog(did, nombre + ": " + t[2], t[3], otros + [("Volver", R, GRIS)])
    D[E] = dialog(E, nombre + ": Encargos", encargo, [("Volver", R, GRIS)])
    APPLY.append({"uuid": uuid, "slug": slug, "name": nombre, "title": titulo, "dialog": R, "lines": lineas})

def P_(color, n): return "§%s§l%s:§r " % (color, n)
def acc(t): return "§7§o(" + t + ")§r\n\n"

# 0 ---------------- MASH BURNEDEAD ----------------
M = P_("e", "Mash")
npc(0, "8c3a4e1d-4fce-4453-ae1e-58e6208103e5", "mash_burnedead", "Mash Burnedead", "minecraft:entity.player.burp",
    acc("Un chico de pelo negro y cara inexpresiva hace flexiones con un solo dedo. Encima de su espalda hay tres sacos de piedra y, encima de los sacos, un plato con un pastelito de crema intacto") + M +
    "Hola.\n\n" + acc("Sigue haciendo flexiones") + M +
    "Soy Mash. Aventurero. Estoy entrenando. §7Si vienes a por el pastelito, no.",
    [("💪 ¿Por qué entrenas tanto?", ORO, "Nacido sin éter",
      acc("Se levanta. Los sacos de piedra caen al suelo y la sala tiembla") + M +
      "En Eldoria todo el mundo nace con un poco de éter. Hasta las gallinas, creo. §cYo no.§r Ni una gota.\n\n"
      "Mi abuelo, §6Regro§r, me encontró en el bosque cuando era un bebé. Me escondió en una cabaña para que los guardias de la Torre no se me llevaran. Decía que a los que nacen sin magia los consideran un §cdefecto§r y los hacen desaparecer.\n\n"
      "Así que entrené. Mucho. Todos los días.\n\n"
      + acc("Cierra el puño. Las venas de su brazo parecen raíces") + M +
      "Ahora, cuando un mago me lanza una bola de fuego, la aparto con la mano. §7No es magia. Son músculos.§r"),
     ("🪄 ¿Y el decreto de la Alta Concordia?", AZUL, "Magia sin acreditación",
      acc("Ladea la cabeza, muy serio") + M +
      "Los guardias me pararon la semana pasada. Dijeron que estaba usando magia sin acreditación porque partí una roca en dos con un dedo.\n\n"
      "Les expliqué que no era magia. No me creyeron. Entonces partí otra roca. Tampoco.\n\n"
      "§7Al final el Gran Canciller Vaelen vino en persona, me miró un rato largo y dijo: «Dejadle. Esto no lo cubre ninguna ley».§r\n\n"
      + M + "Creo que fue un cumplido. §eMe dieron un pastelito por las molestias.§r Bueno, lo cogí yo. De la mesa del Canciller."),
     ("🍰 ¿Qué es eso de los pastelitos?", BLANCO, "El sentido de la vida",
      acc("Por primera vez, sus ojos brillan") + M +
      "Pastelitos de crema. Masa por fuera, crema por dentro. Es la mejor cosa que ha creado el ser humano. §7Mejor que la magia. Mejor que las espadas. Mejor que los dragones.§r\n\n"
      "Mi abuelo me hacía uno cada noche. Cuando tenía miedo, me hacía dos.\n\n"
      "En la cocina del Gremio los hacen bastante bien. §cNo tan bien como el abuelo.§r Pero bastante.\n\n"
      + acc("Mira el pastelito del plato y luego hacia la puerta del bosque") + M +
      "Este no es para mí. §dEs para alguien.§r"),
     ("💘 ¿Para quién es el pastelito?", ROSA, "Ushio",
      acc("Se queda totalmente quieto. Luego se pone rojo desde el cuello hasta las orejas, muy despacio, como un hierro en la fragua") + M +
      "Para §dUshio§r. La elfa.\n\n"
      "Un día me perdí en el bosque, persiguiendo a un jabalí que se había comido mi merienda. Ella me encontró. Yo estaba atascado entre dos árboles porque había intentado pasar por el medio en vez de rodearlos.\n\n"
      "§7Ella no se rió de mí. Bueno, sí se rió. Pero luego me ayudó.§r\n\n"
      + acc("Se toca el pecho, confuso") + M +
      "Desde ese día, cuando pienso en ella me pasa algo aquí. Como cuando hago mil abdominales, pero sin hacerlas. §dCreo que estoy enfermo.§r\n\n"
      "Le pregunté al cura de la Catedral. Me dijo que eso se llama amor y que no tiene cura. §cQué miedo.§r"),
     ("💌 ¿Le has dicho lo que sientes?", ROSA, "La declaración (intento nº 14)",
      acc("Asiente con mucha seriedad y saca una lista arrugada") + M +
      "Lo he intentado catorce veces.\n\n"
      "§e1.§r Le llevé una flor. La arranqué con raíz y todo. Era un roble.\n"
      "§e2.§r Le escribí una carta. Solo ponía «hola». Me pareció suficiente.\n"
      "§e3.§r Hice quinientas sentadillas delante de su casa para que viera lo fuerte que soy. Se asustó.\n"
      "§e4 al 13.§r Me quedé callado delante de ella. Me pongo nervioso. Mis músculos no saben qué hacer.\n\n"
      + acc("Coge el plato con mucho cuidado, como si fuera de cristal") + M +
      "§dEl intento catorce es este pastelito.§r Es lo más valioso que tengo. Si se lo doy, entenderá.\n\n"
      "§7Si no lo entiende, haré otro. Y otro. Hasta que lo entienda. No me rindo. Nunca me he rendido en nada."),
     ("⚔ ¿Qué opinas de los otros pretendientes?", ROJO, "Rivales",
      acc("Frunce el ceño. Hace crujir los nudillos uno por uno") + M +
      "§bLance§r es mi amigo. Pero lleva un colgante con un dibujo de Ushio al lado del de su hermana. §cAmigo, pero rival.§r\n\n"
      "El del castillo que anda, §6Howl§r, le regala cosas que brillan. Yo no tengo cosas que brillen. Tengo músculos. Brillan un poco cuando sudo.\n\n"
      "El de las llamas azules, §9Rin§r, cocina bien. §cEso es un problema serio.§r\n\n"
      "El señor de los cuernos, §8Elias§r, me da un poco de miedo. Y el señor de la corbata, §2Loid§r, me analiza cuando hablo. Dice que soy «un factor imprevisible».\n\n"
      + M + "§7No sé qué significa. Pero creo que voy ganando.")],
    "Sigue entrenando.",
    acc("Se agacha y levanta una piedra del tamaño de un carro sin esfuerzo") + M +
    "Necesito ingredientes para el pastelito perfecto: §ehuevos, azúcar, trigo y leche§r. Los de la cocina me han prohibido entrar después de lo del horno.\n\n"
    "Si encuentras un sitio en el bosque con flores bonitas, dímelo. §dQuiero llevar a Ushio a merendar allí.§r\n\n"
    "§7Y si ves a un mago presumiendo de que nadie puede vencerle... mándamelo. Necesito practicar.",
    ["§7*hace flexiones con un dedo*", "Esto no es magia. Son músculos.", "§dEste pastelito es para Ushio. No lo toques.", "¿Ushio come pastelitos? ...Tiene que comerlos.", "Intento número catorce. Esta vez sí.", "§7Me pasa algo en el pecho cuando pienso en ella."])

# 1 ---------------- LANCE CROWN ----------------
L = P_("b", "Lance")
npc(1, "b8e9241a-2b57-4b0b-bbc4-f92abbf2d054", "lance_crown", "Lance Crown", "minecraft:block.respawn_anchor.charge",
    acc("Un joven de pelo claro y mirada fría está apoyado contra la pared. Dos líneas negras le cruzan la cara. Las piedras sueltas del suelo flotan a su alrededor, como si el aire pesara distinto cerca de él") + L +
    "Si vienes a pedirme que me una a tu grupo, la respuesta es no.\n\n"
    + acc("Abre un colgante, lo mira un segundo y lo cierra rápido") + L +
    "§7...Lance Crown. Aventurero del Gremio. ¿Qué quieres?",
    [("🌑 ¿Qué es esa magia que hace flotar las piedras?", AZUL, "Gravis",
      acc("Levanta dos dedos. El suelo bajo tus pies cruje y de repente pesas el doble") + L +
      "§bMagia de gravedad.§r Controlo el peso de las cosas. Puedo hacer que una flecha caiga al suelo antes de salir del arco... o que un ogro no pueda levantarse.\n\n"
      "Las dos marcas de mi cara son de nacimiento. En la Torre de Valdoria dicen que solo una persona entre mil nace con dos líneas. §7Los de tres líneas son leyendas. Y los de cuatro... no se habla de ellos.§r\n\n"
      + acc("Baja los dedos. Vuelves a pesar lo normal") + L +
      "Tengo mi acreditación de la Alta Concordia en regla, por si te lo preguntabas. §7No soy un aficionado."),
     ("📿 ¿Qué guardas en ese colgante?", ORO, "Anna",
      acc("Duda. Luego lo abre con cuidado, como quien enseña algo sagrado") + L +
      "Mi hermana pequeña, §eAnna§r.\n\n"
      "Nació enferma. Su cuerpo no aguanta el éter que lleva dentro, y la gastaba poco a poco, como una vela. Mis padres pagaron sanadores de todo Eldoria. Ninguno sirvió.\n\n"
      "§cYo le di parte de mi magia para mantenerla con vida.§r Por eso entré en el Gremio: los contratos de las mazmorras se pagan bien y las medicinas de la Catedral son caras.\n\n"
      "§7Todo lo que hago, lo hago por ella. Eso no ha cambiado.§r\n\n"
      + acc("Cierra el colgante. Tarda un poco más de lo normal") + L +
      "...Casi todo."),
     ("💘 ¿Qué hay en el otro lado del colgante?", ROSA, "La otra cara",
      acc("Se queda helado. Las piedras que flotaban a su alrededor caen al suelo de golpe") + L +
      "No hay nada en el otro lado.\n\n"
      + acc("Silencio largo") + L +
      "...Está bien. Hay un dibujo. Lo hice yo. §dEs Ushio, la elfa.§r\n\n"
      "La conocí volviendo de una mazmorra del bosque. Yo estaba herido y no quería que nadie lo supiera. Ella se dio cuenta solo con mirarme. Me vendó el brazo sin preguntar nada y me dio hojas de menta para el dolor.\n\n"
      "Antes de irse me dijo: «Tienes cara de llevar demasiado peso tú solo».\n\n"
      + acc("Aprieta el colgante en el puño") + L +
      "§bYo controlo la gravedad. Nadie me había dicho nunca que pesaba demasiado.§r Desde entonces, cuando la veo, siento que todo es más ligero. §dEs insoportable.§r"),
     ("💌 ¿Y por qué no se lo dices?", ROSA, "Orgullo",
      acc("Se cruza de brazos y mira hacia otro lado. Tiene las orejas rojas") + L +
      "Porque no soy idiota como Mash, que le lleva pasteles. Ni un payaso como Howl, que le escribe poemas con purpurina.\n\n"
      "Tengo un plan. Primero, convertirme en el mejor aventurero del Gremio. Segundo, conseguir la cura para Anna. Tercero... §dtercero, ir a verla con algo digno de ella.§r\n\n"
      + acc("Baja la voz") + L +
      "§7El otro día pasó por delante del Gremio y me saludó. Me olvidé de mi magia. Una mesa se quedó flotando dos horas.§r\n\n"
      + L + "§cSi se lo cuentas a alguien, te dejo pegado al techo una semana."),
     ("⚔ ¿Qué piensas de Mash?", BLANCO, "El rival sin magia",
      acc("Resopla") + L +
      "Mash Burnedead. No tiene ni una gota de éter y aun así le he visto partir un golem de piedra de un puñetazo. §7Mi gravedad no le hace nada. Se levanta igual. Es absurdo.§r\n\n"
      "Es mi amigo. No se lo digas tampoco.\n\n"
      "Pero si cree que Ushio va a enamorarse de alguien porque le regale pastelitos de crema...\n\n"
      + acc("Se queda pensando") + L +
      "...¿A Ushio le gustan los pastelitos? §dNecesito saberlo. Por nada.")],
    "Lárgate. Tengo cosas que hacer.",
    acc("Te mira de arriba abajo, calculando") + L +
    "Los sanadores de la Catedral dicen que hay una flor en las mazmorras de §5Valoria§r que podría ayudar a Anna. Si alguna vez bajas allí y ves algo que brille raro entre las piedras, avísame. §7Pagaré bien.§r\n\n"
    "Y... si ves a Ushio por el bosque, dime si está bien. §dSolo eso. Que está bien.",
    ["§7*las piedras flotan a su alrededor*", "Todo lo hago por Anna.", "§dNo estoy mirando hacia el bosque. Estoy vigilando.", "Mash, deja de comer pastelitos delante de mí.", "§7*abre el colgante, mira el otro lado y lo cierra rápido*", "Si Howl le regala otra joya a Ushio, lo aplasto."])

# 2 ---------------- LOID FORGER ----------------
F = P_("2", "Loid")
npc(2, "111f4185-5a69-48b1-92a2-21c95dba2553", "loid_forger", "Loid Forger", "minecraft:item.book.page_turn",
    acc("Un hombre rubio, con traje impecable y una sonrisa perfectamente amable, ojea un libro en la sala del Gremio. Has tenido la sensación de que te miraba incluso antes de que entraras por la puerta") + F +
    "Buenos días. Loid Forger, médico de almas de profesión y aventurero en mis ratos libres. §7Un placer.§r\n\n"
    + acc("Te escanea en medio segundo: botas, manos, arma, postura") + F +
    "Vienes del este, has dormido poco y llevas la espada demasiado baja. §7Perdona, deformación profesional.",
    [("🕶 ¿Médico de almas? ¿En serio?", MORADO, "Crepúsculo",
      acc("Mira alrededor. Baja la voz sin dejar de sonreír") + F +
      "Oficialmente, ayudo a la gente a dormir mejor y a hablar de sus problemas. Extraoficialmente...\n\n"
      "Antes servía a un reino del otro lado del mar, §6Westalis§r. Allí me conocían por un nombre en clave: §2Crepúsculo§r. Mi trabajo era evitar guerras antes de que empezaran. Sin espadas. Con información.\n\n"
      "§7He sido doscientas personas distintas. Comerciante, sacerdote, guardia, noble arruinado. Ninguna era yo.§r\n\n"
      + acc("Cierra el libro") + F +
      "Vine a Eldoria siguiendo una pista: alguien en este reino está provocando que las mazmorras se desborden a propósito. §cY quiero saber quién.§r"),
     ("🏠 ¿Tienes familia?", ORO, "La familia Forger",
      acc("Su sonrisa se queda quieta un instante, como un reloj que se para") + F +
      "Tuve una. O eso parecía. En mi última misión necesitaba una esposa y una hija para infiltrarme en una academia de nobles. Así que las... busqué.\n\n"
      "Una niña huérfana, §dAnya§r, que juraba que podía leer la mente y adoraba los cacahuetes. Y una mujer amable, §cYor§r, que trabajaba en el ayuntamiento y era sospechosamente buena con los cuchillos.\n\n"
      "§7La misión terminó. Cada uno siguió su camino. Era lo previsto. Era lo correcto.§r\n\n"
      + acc("Saca un cacahuete del bolsillo y lo mira") + F +
      "Anya está bien, me escribe cartas con muchas faltas. Yor también. Y yo... §7yo aprendí que una familia falsa puede enseñarte cosas muy de verdad."),
     ("💘 ¿Qué es la Operación Elfa?", ROSA, "Operación Elfa",
      acc("Se le cae el libro. Lo recoge enseguida, recupera la sonrisa... y se le vuelve a caer") + F +
      "No sé de qué me hablas.\n\n"
      + acc("Ves asomar del libro una hoja: «OPERACIÓN ELFA — OBJETIVO: USHIO»") + F +
      "...Está bien. §dUshio§r, la elfa del bosque. Llegó al Gremio para entregar unas hierbas y yo la analicé como analizo a todo el mundo: postura, manos, mirada, posibles armas.\n\n"
      "Resultado del análisis: §cnada§r. No pude leerla. Ni una mentira, ni un secreto, ni una segunda intención. Era exactamente lo que parecía.\n\n"
      "§7En veinte años de oficio no había conocido a nadie así.§r\n\n"
      + acc("Se ajusta la corbata. Le sudan las manos") + F +
      "Desde entonces mi pulso sube a 140 cuando la veo. He calculado ochenta y siete formas de iniciar una conversación con ella. §dLas ochenta y siete fallan en la fase uno: abrir la boca."),
     ("📋 ¿Cuál es el plan de la operación?", ROSA, "Fases de la misión",
      acc("Despliega un pergamino lleno de flechas, horarios y dibujos. Uno de los dibujos es un corazón tachado y vuelto a dibujar varias veces") + F +
      "§eFase 1:§r reconocimiento. Sus horarios, sus caminos, sus flores favoritas. §7Completado. No preguntes cómo.§r\n"
      "§eFase 2:§r contacto casual. Coincidir en el mercado de Valdoria y comentar algo inteligente sobre el tiempo. §cFallida. Dije «hace tiempo». Solo eso.§r\n"
      "§eFase 3:§r regalo discreto. Un libro de poemas de los bardos del sur. §cFallida. Howl le regaló un ramo de estrellas fugaces el mismo día.§r\n"
      "§eFase 4:§r cena. En el Gremio. Mesa junto a la ventana. Conversación con temas preparados.\n\n"
      + acc("Se masajea las sienes") + F +
      "He desarmado bombas con menos presión. He mentido a reyes sin pestañear. Y no consigo decirle a una elfa que me gusta su risa.\n\n"
      "§7Westalis me entrenó para todo. Menos para esto."),
     ("🔍 ¿Qué sabes de los demás pretendientes?", AZUL, "Informe de competencia",
      acc("Saca una libreta y lee con tono de informe oficial") + F +
      "§eMash Burnedead:§r fuerza física fuera de cualquier escala. Imprevisible. Peligro: alto. Estrategia: pasteles.\n"
      "§bLance Crown:§r orgulloso, leal, obsesionado con su hermana. Peligro: medio. §7Lleva su dibujo en un colgante. Peligro: alto.§r\n"
      "§9Rin Okumura:§r hijo de un demonio, se le prende la cola cuando se pone nervioso. Cocina sorprendentemente bien. Peligro: alto.\n"
      "§6Howl:§r mago vanidoso, mentiroso compulsivo, cambia de nombre como de capa. §cPeligro: crítico.§r Es encantador y lo sabe.\n"
      "§8Elias Ainsworth:§r no tengo datos fiables. Ni siquiera sé si es humano. §7Ushio le habla con mucha ternura. Peligro: desconocido.§r\n\n"
      + F + "§7Conclusión: estoy en clara desventaja. Como siempre. Y como siempre, voy a ganar.")],
    "Que tengas un buen día. Ten cuidado con el lado izquierdo.",
    acc("Te pasa una nota doblada, sin que nadie más lo vea") + F +
    "Te contrato oficiosamente. Si en las mazmorras encuentras §cdocumentos, sellos o cartas con un emblema que no reconozcas§r, tráemelos sin leerlos. Alguien está moviendo hilos en Eldoria y quiero saber de quién son las manos.\n\n"
    "Ah, y... §dsi Ushio comenta alguna vez qué flores le gustan, apúntalo.§r Es para la operación. Información estratégica.",
    ["§7*finge leer un libro mientras vigila la puerta*", "Fase cuatro... esta vez funcionará.", "§dPulso: 140. Ushio a la vista.", "Un buen espía no se enamora. ...Un buen espía.", "§7Anya me diría que estoy haciendo el ridículo.", "Hace tiempo. ...No, eso ya lo dije."])

# 3 ---------------- RIN OKUMURA ----------------
RI = P_("9", "Rin")
npc(3, "ab4a9e75-0f68-4f17-baf0-017bf1ba4333", "rin_okumura", "Rin Okumura", "minecraft:item.firecharge.use",
    acc("Un chico de pelo negro, con colmillos y orejas algo puntiagudas, lleva una espada envuelta en una funda roja a la espalda. De su cinturón asoma una cola negra que se mueve como la de un gato nervioso. Huele a guiso") + RI +
    "¡Eh! ¡Tú! ¿Has comido? Tienes cara de no haber comido.\n\n"
    + acc("Te pone un cuenco de sopa en las manos sin esperar respuesta") + RI +
    "Rin Okumura. Aventurero. §9Y algún día, el mejor exorcista de Eldoria.",
    [("🔥 ¿Por qué tienes cola?", AZUL, "Hijo del abismo",
      acc("Se rasca la nuca. La cola se esconde detrás de su pierna") + RI +
      "Porque mi padre es un demonio. Y no uno cualquiera: §cel Señor del Abismo§r, el que gobierna el otro lado de los portales del Nether.\n\n"
      "Nací con su sangre. Si no fuera por esta espada, §6Kurikara§r, ya habría ardido por dentro. La espada sella mi parte de demonio. §cCuando la desenvaino...§r\n\n"
      + acc("La saca un palmo. Unas llamas azules le envuelven los brazos y el pelo. El aire se vuelve frío y caliente a la vez. Vuelve a envainarla") + RI +
      "...pasa eso. §9Fuego azul.§r Quema demonios, quema maldiciones y, si no tengo cuidado, quema la cocina.\n\n"
      "§7La Alta Concordia me ha dado una acreditación especial. Bueno, «especial». Pone «portador de llama infernal, vigilar».§r"),
     ("⛪ ¿Quién te crió?", ORO, "Shirō",
      acc("Se le apaga la sonrisa un momento") + RI +
      "Un sacerdote. §6Shirō Fujimoto§r. Nos recogió a mi hermano gemelo §bYukio§r y a mí cuando éramos bebés. Nos crió en una iglesia como si fuéramos suyos.\n\n"
      "Era un viejo pesado, gruñón y fumador. §7El mejor padre del mundo.§r\n\n"
      "Cuando mi padre de verdad vino a por mí a través de un portal, Shirō se puso en medio. §cMurió protegiéndome.§r\n\n"
      + acc("Aprieta la funda de la espada") + RI +
      "Por eso estoy aquí. Voy a hacerme tan fuerte que algún día cruzaré ese portal y le daré un puñetazo a ese demonio en toda la cara. §9En nombre de mi viejo.§r\n\n"
      "Yukio dice que soy un idiota. Probablemente tenga razón. §7Pero es mi hermano pequeño, aunque naciera con gafas y sepa más que yo."),
     ("🍳 ¿Sabes cocinar?", BLANCO, "El cocinero del Gremio",
      acc("Se le ilumina la cara") + RI +
      "¡Claro! En la iglesia cocinaba yo para todos. Pescado al horno, croquetas, guiso de setas del bosque, tortilla... §e¡y el mejor arroz con huevo de toda Eldoria!§r\n\n"
      "Los de la cocina del Gremio me dejan ayudar a veces. Bueno, me dejaban, hasta que me puse nervioso y la cola se me prendió con el fuego azul. §7Ahora me dejan pelar patatas. Desde fuera.§r\n\n"
      + acc("Se sonroja") + RI +
      "Pero ahora cocino en mi casa. §dPara una persona.§r Bueno, aún no lo sabe. Pero cocino para ella."),
     ("💘 ¿Para quién cocinas?", ROSA, "Ushio",
      acc("La cola se le pone de punta. Por un instante salen chispas azules de sus orejas") + RI +
      "¡No cocino para nadie! ¡Cocino para mí! ¡Me gusta comer mucho!\n\n"
      + acc("Se rinde. Se deja caer en un banco") + RI +
      "...Para §dUshio§r.\n\n"
      "Los elfos le tienen miedo a los demonios. Es normal, lo entiendo. Una vez, en el bosque, perdí el control y me salió el fuego azul delante de ella. Pensé que saldría corriendo, como todos.\n\n"
      "§7No corrió.§r Se acercó, me miró las llamas y dijo: «Son del color del cielo antes de amanecer. Son bonitas».\n\n"
      + acc("Se tapa la cara con las manos") + RI +
      "§d¡Nadie había dicho nunca que mis llamas fueran bonitas!§r ¡Desde entonces no puedo dejar de pensar en ella! ¡Me tiembla la cola! ¡Se me queman los guisos! ¡Es horrible! ¡Es genial!"),
     ("💌 ¿Y qué vas a hacer?", ROSA, "Plan: bento",
      acc("Saca una caja de comida envuelta en un pañuelo con un nudo en forma de flor") + RI +
      "Le he preparado una cesta. Arroz con forma de conejo, tortilla dulce, croquetas de setas del bosque, porque los elfos no comen mucha carne, ¿verdad? §7Creo. Espero.§r\n\n"
      "Se la voy a llevar al bosque y le voy a decir: «Ushio, ¡me gustas!».\n\n"
      + acc("Se le prende la punta de la cola solo de imaginarlo. La apaga a manotazos") + RI +
      "Bueno, a lo mejor solo le digo «toma». §cEs más seguro.§r\n\n"
      "Lo malo es que §bLoid§r tiene un plan con fases, §eMash§r le lleva pasteles, §6Howl§r tiene un castillo que anda... §9y yo tengo una cola que se incendia.§r\n\n"
      "§7Pero nadie cocina como yo. Eso lo tengo claro."),
     ("✝ ¿Quieres ser paladín?", MORADO, "El sueño de Rin",
      acc("Se pone de pie de un salto, con el puño en alto") + RI +
      "¡Sí! Bueno, quiero ser §6paladín§r, el exorcista más fuerte, el que protege a todos. Dicen que el §6Dios Supremo§r elige a sus paladines él mismo, a dedo, en secreto.\n\n"
      "§7Imagina que el hijo de un demonio se convierte en el campeón de los cielos. Mi padre se moriría de rabia. Sería genial.§r\n\n"
      + acc("Se queda pensativo") + RI +
      "Aunque, si de verdad existe un paladín del Dios Supremo ahora mismo... ¿quién será? §7Seguro que es alguien que nadie se imagina.§r\n\n"
      + RI + "§dYo solo quiero ser lo bastante fuerte para proteger a la gente que quiero. A Yukio. Al Gremio. A ella.")],
    "¡Vuelve a la hora de comer!",
    acc("Te pone un trapo de cocina en el hombro como si ya trabajaras con él") + RI +
    "Necesito §esetas rojas y marrones, huevos, arroz si encuentras, y bayas dulces§r para la cesta de Ushio. Lo de la cocina del Gremio no me lo dejan coger. §7Ya sabes, por lo del incendio.§r\n\n"
    "Y si ves algún §cportal del Nether§r abierto donde no debería, avísame. §9Si algo sale de ahí con mi sangre, es asunto mío.",
    ["§7*la cola se mueve sola*", "¡Has comido? ¡Toma, come!", "§dSon del color del cielo antes de amanecer... dijo eso de mis llamas.", "¡No es fuego, es... vapor! ¡Vapor azul!", "Algún día le daré un puñetazo a mi padre.", "§dUshio... ¿le gustarán las croquetas?"])

# 4 ---------------- HOWL ----------------
H = P_("6", "Howl")
npc(4, "b53b523d-b4f0-4c68-a2b6-648f4541ec00", "howl", "Howl", "minecraft:block.amethyst_block.resonate",
    acc("Un joven de belleza casi irreal, pelo rubio, pendientes de gemas y una chaqueta de cuadros rosas y azules echada sobre los hombros, se mira en un espejo de mano. A su alrededor huele a jardín y a chimenea") + H +
    "¡Ah! Un admirador. No te culpo.\n\n"
    + acc("Hace una reverencia exagerada") + H +
    "Soy §6Howl§r. También me llaman Pendragon, Jenkins, el Gran Mago Errante y, en ciertos pueblos del sur, «ese ladrón de corazones». §7Esto último es injusto. Casi.",
    [("🏰 ¿Es tuyo ese castillo que camina?", ORO, "El castillo ambulante",
      acc("Sonríe con orgullo") + H +
      "¡Claro! Lo has visto pasear por las colinas al este de Valdoria, ¿verdad? Cuatro patas de pájaro, chimeneas por todas partes, humo negro... §7Precioso. Un poco ruidoso.§r\n\n"
      "Por dentro es otra cosa. Tiene una puerta con una rueda de colores: §egiras la rueda y la puerta se abre a otro sitio.§r Una a un puerto, otra a una ciudad de reyes, otra a un prado de flores donde nadie te encuentra.\n\n"
      "§7La negra no la abras nunca. Da a la guerra.§r\n\n"
      + H + "Lo mueve §cCalcifer§r, el demonio de fuego que vive en la chimenea. Se queja mucho. Come leña, cáscaras de huevo y beicon."),
     ("🔥 ¿Quién es Calcifer?", ROJO, "El trato",
      acc("Por primera vez, deja el espejo") + H +
      "Cuando era niño, vi caer una estrella. Una pequeñita, asustada, que iba a apagarse al tocar el suelo. La cogí con las manos... §cy me la tragué.§r\n\n"
      "Así nació Calcifer. Le di mi §ccorazón§r para que siguiera vivo. A cambio, él me da su poder. Es un contrato. Ninguno puede romperlo sin morir.\n\n"
      + acc("Se toca el pecho. Bajo la camisa no se oye nada") + H +
      "§7Por eso soy así, supongo. Sin corazón es fácil enamorarse de todo el mundo y de nadie a la vez.§r\n\n"
      "O eso pensaba.\n\n"
      + acc("Mira hacia el bosque") + H +
      "§dÚltimamente noto algo aquí dentro. Donde no debería haber nada."),
     ("📜 ¿Y la ley de la Alta Concordia?", AZUL, "Licencias",
      acc("Se ríe con elegancia") + H +
      "¡Ah, el decreto! «Toda magia sin acreditación será sancionada». Me pareció muy sensato.\n\n"
      "Por eso tengo acreditación. §eDoce, de hecho.§r Una como Howl, otra como Pendragon, otra como Jenkins, una como un tal Mago Sauce que no sé si existe...\n\n"
      + acc("Saca un abanico de documentos sellados") + H +
      "El Gran Canciller Vaelen me citó para preguntarme cuál era mi nombre real. Le contesté: «¿Y el vuestro?». §7Se quedó muy callado. Interesante, ¿verdad?§r\n\n"
      "§cNo me gustan los reyes que quieren magos para sus guerras.§r Yo me escondo de ellos. Es mi especialidad. Huir con estilo."),
     ("💘 ¿De quién estás enamorado ahora?", ROSA, "Ushio",
      acc("Suspira de forma muy teatral y se deja caer sobre una silla, con el dorso de la mano en la frente") + H +
      "§dUshio.§r La elfa del bosque.\n\n"
      "Yo, Howl, que he roto el corazón de princesas y brujas, que he tenido a medio reino suspirando por mí... me presento ante ella con mi mejor chaqueta, mi mejor pelo, mi mejor sonrisa...\n\n"
      "§c¿Y sabes qué me dijo?§r «Tienes una hoja en el pelo».\n\n"
      + acc("Se lleva la mano al pelo, horrorizado, aunque ahora no hay nada") + H +
      "¡Una hoja! ¡Ni me miró a la cara! Me la quitó con los dedos, sonrió y se fue a seguir recogiendo hierbas.\n\n"
      "§7Nadie me había tratado nunca como a una persona normal.§r §dCreo que voy a morir. Calcifer dice que exagero. Calcifer no tiene sentimientos."),
     ("😱 ¿Qué pasa si te rechaza?", ROSA, "Desesperación",
      acc("Se levanta de un salto. A su alrededor el aire se oscurece y del suelo empieza a brotar un limo verde espeso") + H +
      "¿Rechazarme? ¿A mí?\n\n"
      "§cSi me rechaza me fundiré en un charco de desesperación. Me encerraré en mi cuarto. Me teñiré el pelo de negro. Llamaré a los espíritus de la oscuridad. Dejaré de ser bello.§r\n\n"
      + acc("El limo verde ya te llega a los tobillos. Huele fatal") + H +
      "...Perdón. Me pasa cuando me pongo nervioso. Es un problema de carácter.\n\n"
      + acc("Chasquea los dedos y el limo desaparece. Recupera la compostura") + H +
      "§7Le he regalado un ramo de estrellas fugaces, un collar de rocío congelado y una puerta que da a un prado de flores azules donde nunca llueve.§r\n\n"
      "Y ella me dio las gracias y me regaló una manzana. §dLa tengo encima de la chimenea. Calcifer tiene prohibido comérsela."),
     ("🌹 ¿Qué piensas de tus rivales?", BLANCO, "La competencia",
      acc("Se mira las uñas con aire indiferente") + H +
      "¿Rivales? ¡Qué palabra tan fea!\n\n"
      "§eEl chico de los pastelitos§r es adorable. Como un perrito enorme. §bEl de la gravedad§r se cree misterioso; yo lo inventé, querido. §9El del fuego azul§r cocina bien, lo admito, y tiene una cola muy expresiva.\n\n"
      "§2El del traje§r me sigue por las calles creyendo que no lo veo. Un día de estos le invitaré a té.\n\n"
      + acc("Se pone serio un segundo") + H +
      "Y §8el de los cuernos§r... ese es el único que me preocupa. Es antiguo. Más que yo. §7Y la mira como si ella fuera lo único que entiende del mundo.§r\n\n"
      + H + "Bueno. Da igual. §dYo tengo un castillo que camina.§r Eso hay que tenerlo en cuenta.")],
    "Adiós, querido. No me olvides.",
    acc("Te tiende una pequeña llave de cobre") + H +
    "Si algún día pasas por el puerto o por el prado, llama a la puerta del castillo y dile a Calcifer que vas de mi parte. §7No le ofrezcas agua.§r\n\n"
    "Necesito §eflores azules del bosque, una pluma bonita y polvo de amatista§r. Estoy preparando un hechizo para que el cielo encima de la casa de Ushio se llene de estrellas una noche entera. §dSin que ella sepa que fui yo. Bueno, quiero que lo sepa. Pero con elegancia.",
    ["§7*se mira en un espejo de mano*", "¿Mi pelo está bien? Dime la verdad. No, miénteme.", "§dUshio me quitó una hoja del pelo... y me robó lo que no tengo.", "Calcifer, no te comas la manzana.", "§7*suspira teatralmente*", "Si me rechaza, me convierto en limo. Literal."])

# 5 ---------------- ELIAS AINSWORTH ----------------
EL = P_("8", "Elias")
npc(5, "7d287bf6-68b8-4034-9de1-0fe42c9c6644", "elias_ainsworth", "Elias Ainsworth", "minecraft:block.sculk_sensor.clicking",
    acc("Una figura altísima, con traje negro y capa, tiene en lugar de cabeza un cráneo de bestia con cuernos de ciervo. En las cuencas de los ojos brillan dos luces rojas. Huele a musgo húmedo y a tierra después de la lluvia") + EL +
    "Oh. Hola. ¿Te asusto? Suelo asustar.\n\n"
    + acc("Inclina la enorme cabeza, como un perro curioso") + EL +
    "Me llamo Elias. Elias Ainsworth. Soy un §2magus§r. Algunos me llaman el §8Hijo de las Espinas§r. §7Ahora también soy aventurero. Ruth dice que es bueno que me relacione con humanos.",
    [("🌿 ¿Qué eres exactamente?", MORADO, "Hijo de las Espinas",
      acc("Se queda pensando mucho rato") + EL +
      "No lo sé.\n\n"
      "No soy humano. Tampoco soy un hada del todo. Desperté en un bosque, hace mucho, rodeado de espinas y sin recuerdos. §7Tenía hambre. No sé de qué. Creo que comí cosas que no debería.§r\n\n"
      "Un mago humano, §6Lindel§r, me encontró y me enseñó a hablar, a usar la magia y a vestirme como vosotros. Dice que tengo más de mil años. §7Yo no he contado.§r\n\n"
      + acc("Su forma tiembla un poco. Por un instante ves sombras con ramas y espinas debajo del traje") + EL +
      "Cuando me enfado, mi forma verdadera sale. §cNo te gustaría verla.§r Por eso intento no enfadarme."),
     ("✨ ¿Qué diferencia hay entre magus y hechicero?", AZUL, "Magia y hechicería",
      acc("Levanta una mano. Del suelo brota una enredadera con flores pequeñas que se abren y se cierran como si respiraran") + EL +
      "Los §ehechiceros§r de la Torre de Valdoria obligan al mundo a obedecer. Usan su propio éter, círculos, fórmulas. Es eficaz. §7Un poco ruidoso.§r\n\n"
      "Un §2magus§r no obliga. Pide. Le pido al bosque que me preste su fuerza, a las hadas que me guíen, al viento que me lleve. §7Y a veces dicen que no.§r\n\n"
      "La Alta Concordia no sabía bien cómo clasificarme. El Gran Canciller Vaelen me dio una acreditación provisional y me pidió que no asustara a los niños.\n\n"
      + EL + "§7Lo intento. Los niños se asustan igual. Los perros no. Los perros me quieren."),
     ("🌲 ¿Conoces los bosques de Eldoria?", VERDE, "Los vecinos del bosque",
      acc("Las luces de sus ojos se vuelven más suaves") + EL +
      "Mejor que nadie. Las hadas hablan conmigo. Me cuentan cosas: que los árboles viejos del este están tristes, que en las mazmorras subterráneas algo está bebiendo el agua de las raíces, que §clas brujas§r han vuelto a reunirse en los claros.\n\n"
      "§7También me contaron que en el bosque vive una elfa que canta a las plantas cuando cree que nadie la oye.§r\n\n"
      + acc("Se queda muy quieto") + EL +
      "Las hadas dicen que, cuando ella canta, §dlas flores se abren antes de tiempo§r. Yo fui a comprobarlo. Era verdad."),
     ("💘 ¿Hablas de Ushio?", ROSA, "Algo cálido",
      acc("Se lleva una mano enorme y huesuda al pecho") + EL +
      "Sí. §dUshio.§r\n\n"
      "La primera vez que me vio no gritó. Se quedó mirándome, ladeó la cabeza igual que yo y dijo: «Tus cuernos tienen musgo. Te lo quito si quieres».\n\n"
      "Me lo quitó. Con mucho cuidado. Nadie toca mis cuernos.\n\n"
      + acc("Las luces de sus ojos parpadean") + EL +
      "Desde entonces me pasa algo que no entiendo. §7Cuando ella está cerca, aquí dentro hay algo cálido. Cuando se va, hace frío. He vivido mil años y nunca había sentido frío.§r\n\n"
      "Le pregunté a Silver, mi ama de llaves. Me dio un golpe con la escoba y dijo que eso es estar enamorado. §dNo sé qué hacer con eso. ¿Se cura? ¿Quiero que se cure?§r"),
     ("📖 ¿Qué estás aprendiendo sobre el amor?", ROSA, "Lecciones",
      acc("Saca un cuaderno pequeño, ridículo en sus manos gigantes, lleno de notas con letra torpe") + EL +
      "Estoy apuntando lo que aprendo, para no equivocarme.\n\n"
      "§e1.§r No se puede §cvigilar a alguien desde las sombras del bosque§r toda la noche para asegurarse de que está a salvo. Ruth dice que eso da miedo. Lo he dejado. §7Casi.§r\n"
      "§e2.§r No se le pueden regalar §chuesos de animales bonitos§r. Por lo visto no son bonitos para todo el mundo.\n"
      "§e3.§r Hay que §epreguntar§r qué quiere la otra persona. No decidir por ella.\n"
      "§e4.§r A Ushio le gustan las §dflores que solo se abren de noche§r. Yo sé dónde crecen.\n\n"
      + acc("Cierra el cuaderno") + EL +
      "§7Lindel dice que soy como un niño aprendiendo a andar. Puede ser. Pero quiero aprender bien. Por ella."),
     ("⚔ ¿Qué opinas de los demás que la cortejan?", ROJO, "Celos",
      acc("Su sombra se alarga por el suelo y por un momento parece tener ramas y espinas. La sala se enfría") + EL +
      "El mago del castillo le regala estrellas. El chico del fuego azul le cocina. El fuerte le lleva pastelitos. El de la gravedad la mira de lejos. El del traje la estudia.\n\n"
      + acc("Las espinas vuelven a esconderse bajo el traje") + EL +
      "Silver dice que lo que siento ahora se llama celos. §cNo me gusta. Me hace querer ser mi forma verdadera.§r\n\n"
      "Pero he aprendido algo: §7Ushio no es un tesoro que se gana. Ella elige.§r Y si me elige a mí, a un monstruo de espinas... §dme pasaré otros mil años intentando merecerlo.§r\n\n"
      "Y si no... seguiré cuidando su bosque desde lejos. §7Eso me lo permite la lección número uno. Desde lejos. No toda la noche.")],
    "Que las hadas te guíen.",
    acc("Te da una pequeña bolsita de tela que huele a hierbas") + EL +
    "Llévala en el bolsillo; las hadas pequeñas no te molestarán.\n\n"
    "Si en el bosque ves §cárboles secos sin motivo, círculos de setas negras o brujas reunidas en un claro§r, ven a decírmelo. Algo está envenenando las raíces cerca de donde vive Ushio, §dy no voy a permitirlo.§r\n\n"
    "§7Y si sabes cómo se regala una flor sin dar miedo... también me interesa.",
    ["§7*las luces de sus ojos parpadean*", "¿Te asusto? Suelo asustar.", "§dCuando Ushio está cerca, hace calor aquí dentro.", "Lección uno: no vigilar desde las sombras. ...Desde lejos sí.", "Las hadas dicen que las flores se abren cuando ella canta.", "§7*tiene musgo en los cuernos*"])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(D), min(D), max(D))
