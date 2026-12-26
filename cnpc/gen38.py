# -*- coding: utf-8 -*-
# Iguin, la Bruja vendedora de Libros (biblioteca de la Torre de Valyria): lore y senda "Horno: Abierto" (Furnace Unsealed)
# Dialogos 10530-10699, misiones 134-147, funciones sexyland:iguin/*
import os, json
from gen import *
from cnpcfmt import fmt
O = OUT + "/iguin"
for d in ("dialogs", "quests", "functions"): os.makedirs(O + "/" + d, exist_ok=True)
D = {}; Q = {}; F = {}; FX = {}
UUID = "4498856d-8bec-441b-b18c-ee0775f16c3a"
I_ = "§5§lIguin:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
VINO = 9109644
def dlg(did, title, text, opts, fx=None, quest=-1, avq=None, score=None):
    assert did not in D, did
    s = dialog(did, title, text, opts, quest=quest, avq=avq)
    if fx: FX[did] = fx
    if score is not None:
        s = s.replace('"AvailabilityScoreboardObjective": "", "AvailabilityScoreboardType": 0, "AvailabilityScoreboardValue": 0',
                      '"AvailabilityScoreboardObjective": "sl_yami", "AvailabilityScoreboardType": 1, "AvailabilityScoreboardValue": %d' % score)
    D[did] = s

PJ = {1: "SirCalus", 2: "Ushio", 3: "Pinki", 4: "Leon", 5: "Arven Goldwyn", 6: "Alaric von Draken", 7: "Jawi Roble", 8: "Valha Holheart", 9: "Buzarro"}
ROOT0 = 10530; ROOTS = [ROOT0 + i for i in range(10)]; ROOT_FALLBACK = 10540
QUIEN, SOMBRERO, LIBROS, QIFREY, TORRE, OJO, REY, DEDOS, HORNO, SOMBRAS, PRECIO, LEYES = range(10541, 10553)
LORE, HUB, COPIAS = 10560, 10561, 10562
QID = list(range(134, 148))
BACK = [("◀ Volver con Iguin", r, GRIS) for r in ROOTS] + [("◀ Volver con Iguin", ROOT_FALLBACK, GRIS)]
FINQ = [("Cerrar el libro.", -1, GRIS)]

# ================= SALUDOS =================
SALUDO = {
 0: acc("Entre dos estanterías, donde hace un momento no había nadie, una mujer pasa las páginas de un libro ilustrado. El ala de su sombrero le oculta el rostro; en su lugar, un único ojo dibujado sobre la máscara parece seguirte. No levanta la cabeza, pero deja de leer") + I_ +
    "Qué silencioso caminas. La mayoría entra en una biblioteca como quien entra en un establo.\n\n§7Acércate, no muerdo. Los libros, algunos, sí.§r Me llamo Iguin. Vendo cuentos ilustrados. Y tú tienes cara de no haber encontrado todavía el tuyo.",
 1: acc("La mujer cierra el libro con dos dedos, muy despacio, como si no quisiera despertar lo que hay dentro") + I_ +
    "§6SirCalus.§r Qué luz tan incómoda traes. Se me borran las sombras de los estantes cuando pasas.\n\n"
    "He leído sobre ti. No en los pasquines de la plaza: en los márgenes. Los márgenes son más sinceros. Dicen que un capitán te enseñó a §4cortar§r la magia. §7Qué hermoso. Qué triste.§r Aprender a cerrar todas las puertas antes de haberte asomado a una sola.\n\n§7¿Y si yo te enseñara a abrirlas?",
 2: acc("Iguin ladea la cabeza. La pupila pintada de la máscara se detiene en tus orejas") + I_ +
    "§dUshio.§r Una elfa que lee antes de tocar. No sabes lo raro que es eso en esta torre.\n\n"
    "Te escriben poemas, ¿verdad? Tantos que podrías empapelar una habitación con ellos. Yo no te traigo versos, querida. §7Te traigo un libro que no habla de ti.§r Espera que lo escribas tú. §7Me pregunto cuál de los dos regalos te da más miedo.",
 3: acc("Iguin se agacha hasta que la máscara queda a la altura de tus ojos. Huele a tinta y a flores secas") + I_ +
    "§dPinki.§r Déjame adivinar: te han dicho que primero necesitas un papel, un sello, un permiso y tres firmas para poder hacer magia.\n\n"
    "Cuando yo tenía tu ilusión me dijeron lo mismo. §7Que ciertas cosas no eran para mí.§r Es una frase curiosa. La repiten siempre los que ya están dentro, y siempre mientras cierran la puerta. §5Siéntate. Este libro no pide papeles.",
 4: acc("Antes de que tu mano llegue a la funda, Iguin ya ha levantado las suyas, vacías, con una cortesía exagerada") + I_ +
    "§bLeon.§r Tranquilo. Si quisiera hacerte daño, no estaría de pie entre un hombre armado y una colección de primeras ediciones.\n\n"
    "Vienes de un lugar donde alguien abrió un frasco que debía seguir cerrado. Por eso miras las cosas prohibidas como otros miran a los perros rabiosos. §7Lo comprendo.§r Pero dime: ¿quién sufrió más aquella noche? §5¿Los que sabían lo que había en el frasco… o los que no?",
 5: acc("Iguin hace una reverencia impecable. Demasiado impecable") + I_ +
    "§6Gran Maestre Arven Goldwyn.§r Qué honor. ¿Vienes a comprar o a detenerme? Pregunto por saber en qué estante dejo el libro.\n\n"
    "Tú también repartes papeles que dicen quién puede y quién no, Maestre. Aunque tú, al menos, los firmas mirando a la cara. §7Por eso todavía no he cambiado de sala al oír tus pasos.",
 6: acc("El libro se le cae de las manos. No llega a tocar el suelo: se queda suspendido, abierto, temblando. Iguin no lo recoge") + I_ +
    "Oh.\n\n§5Alaric von Draken.§r Eso pone en la primera página, sí. Pero alguien ha pegado esa hoja sobre otra mucho más antigua, y el pegamento… §7no, no diré lo que hay debajo. Las brujas vivimos mucho porque sabemos cuándo cerrar un libro.§r\n\n"
    "Pasa, mi señor. Mira cuanto quieras. §7Me temo que ya lo has leído todo.",
 7: acc("Iguin acaricia el lomo de un tomo encuadernado en corteza") + I_ +
    "§aJawi Roble.§r ¿Sabías que el papel es madera a la que alguien convenció de escuchar?\n\n§7Tienes el apellido perfecto para un libro, y la cabeza lo bastante dura para el que tengo en mente.",
 8: acc("Iguin baja la voz sin que se lo pidas") + I_ +
    "§bValha Holheart.§r Hay personas a las que les arrancaron una página. Se les nota al andar: pisan con cuidado, como si el suelo también pudiera faltar.\n\n§7No voy a preguntarte cuál fue. Yo solo vendo tinta. Lo que se escriba encima del hueco es cosa tuya.",
 9: acc("Iguin suelta una risita detrás de la máscara y aparta un tintero de tu alcance") + I_ +
    "§6Buzarro.§r El que toca primero y lee después. ¡Me encantan! Sois los que hacen avanzar la historia. §7También sois los que salen en las notas a pie de página, normalmente en pasado.§r\n\nVen, ven. Tengo justo el libro que no deberías abrir.",
}
MENU = "\n\n" + acc("Extiende sobre la mesa una tela negra. Encima hay un solo libro, sin título. La cubierta está caliente") + I_ + "§7¿Qué deseas leer hoy?"
def root_opts():
    return [("📕 «Horno: Abierto» (misiones)", HUB, ORO), ("📖 Cuéntame historias de Eldoria", LORE, MORADO), ("🎭 ¿Quién eres tú, Iguin?", QUIEN, BLANCO),
            ("🏛 ¿Qué haces dentro de la Torre?", TORRE, BLANCO), ("🖋 He perdido o gastado algo tuyo", COPIAS, VERDE), ("Solo estaba mirando.", -1, GRIS)]
for i, r in enumerate(ROOTS):
    dlg(r, "Iguin, vendedora de libros" if i == 0 else "Iguin · Un libro para " + PJ[i], SALUDO[i] + MENU, root_opts(), fx="raiz", score=i)
dlg(ROOT_FALLBACK, "Iguin, vendedora de libros", SALUDO[0] + MENU, root_opts(), fx="raiz")

# ================= LORE =================
LB = [("📖 Otra historia", LORE, MORADO)] + BACK
dlg(LORE, "Iguin: Cuentos ilustrados",
    acc("Pasa el dedo por los lomos. Cada libro que toca se inclina un poco hacia ella, como un gato") + I_ +
    "Mis favoritos, ordenados de menos a más peligroso. Los de arriba se los leo a los niños. Los de abajo §7me los leo yo cuando quiero no dormir§r.\n\n¿Cuál abrimos?",
    [("🪶 El ala del sombrero", SOMBRERO, BLANCO), ("📚 Los cuentos que son sellos", LIBROS, BLANCO), ("🦋 El maestro del parche (Qifrey)", QIFREY, AZUL),
     ("👁 La Orden del Ojo Ciego", OJO, MORADO), ("⚖ Quién decidió que la magia tuviera dueño", LEYES, MORADO), ("👑 El Rey de las Maldiciones", REY, ROJO),
     ("🖐 Los Veinte Sellos", DEDOS, ROJO), ("🔥 El libro que está caliente", HORNO, ROJO), ("🐺 Las Diez Sombras", SOMBRAS, AZUL), ("🩸 ¿Qué precio tiene todo esto?", PRECIO, ORO)] + BACK, fx="lore")
dlg(QUIEN, "Iguin: La máscara",
    acc("Se lleva una mano al ala del sombrero. Por un instante parece que va a levantarla. Solo la endereza") + I_ +
    "¿Yo? Una vendedora. Voy de feria en feria con una maleta de cuentos y me fijo en quién se queda mirando el escaparate cuando ya se han ido todos.\n\n"
    "Siempre hay uno. Una niña con los zapatos rotos. Un mozo de cuadra. Un soldado viejo. Alguien a quien le dijeron que la magia se nace o no se nace, y que aun así §lno ha podido dejar de mirar§r. §7A ese le vendo un libro. A veces se lo regalo.§r\n\n"
    "La Concordia dice que soy una criminal. Mildr, que soy una tentadora. Un niño de la ciudad baja me llamó una vez «la señora de los dibujos». §7Me quedo con el niño.§r\n\n"
    "¿Lo que hay debajo de la máscara? " + "§7Qué pregunta tan personal. Digamos que hace mucho una muchacha quiso aprender, y le enseñaron otra cosa. Cuando terminó, ya no tenía cara para volver a casa. Así que se dibujó una.",
    [("🪶 ¿Por qué ese sombrero?", SOMBRERO, BLANCO), ("🩸 ¿Y qué ganas tú?", PRECIO, ORO)] + BACK, fx="intimo")
dlg(SOMBRERO, "Iguin: El ala del sombrero",
    acc("Dibuja en el aire, con la uña, la silueta de dos sombreros: uno puntiagudo, otro de ala ancha") + I_ +
    "Cuenta la historia que, antes de Valdoria, los magos de Eldoria juraron llevar el rostro descubierto. Un sombrero sin ala. §7«Quien obra a la luz no necesita sombra.»§r Bonito, ¿verdad? Suena a gente honrada.\n\n"
    "Lo que el cuento se salta es que, el mismo día del juramento, encerraron en el sótano todos los libros que no les gustaban. Curar la carne con tinta: prohibido. Tocar la memoria: prohibido. Preguntar por qué: §lprohibidísimo§r.\n\n"
    "Unos cuantos se marcharon aquella noche con lo que pudieron cargar. Se pusieron alas anchas en el sombrero, para que nadie supiera adónde miraban. §7Desde entonces, en Eldoria, un ala que tape los ojos es confesión suficiente.§r\n\n"
    "¿Que si eran buenos? No, corazón. Algunos hicieron cosas espantosas. §5Pero no las hicieron porque supieran. Las hicieron porque nadie estaba mirando.", LB, fx="lore")
dlg(LIBROS, "Iguin: Los cuentos que son sellos",
    acc("Abre un libro infantil. Dibujos de casitas, un río, una luna. Lo gira un cuarto de vuelta y las líneas encajan: es un círculo mágico completo") + I_ +
    "Mira bien. ¿Ves? El tejado es un trazo de viento. El río, uno de agua. Cualquier niño que calque la casita estará copiando, sin saberlo, un conjuro que un arcano tarda nueve años en merecer.\n\n"
    "Yo no hago nada malo. Vendo dibujos. §7Si después un niño repasa las líneas con tinta de verdad…§r bueno. Habrá sido cosa de su talento.\n\n"
    "Hubo una vez una cría que calcó la página equivocada. §7Petrificó su casa. Con su madre dentro.§r\n\n"
    + acc("Cierra el libro. Tarda un poco más de lo necesario en volver a hablar") + I_ +
    "¿Me arrepiento? §5Me lo pregunto cada noche, y cada noche escribo la respuesta en una hoja distinta. No todas dicen lo mismo.", LB, fx="triste")
dlg(QIFREY, "Iguin: El maestro del parche",
    acc("Un aleteo. Una mariposa de luz cruza la sala. Iguin la atrapa entre dos páginas y cierra el libro") + I_ +
    "Las manda él. Vuelan fatal, las pobres. §bQifrey§r, el del Gremio. Qué maestro tan paciente. Qué sonrisa tan bien planchada.\n\n"
    "Te habrá contado que busca unos cuadernos desaparecidos. §7No te habrá contado que los tengo yo, ni qué pone en ellos.§r Nada de recetas para hacer el mal, no te asustes. Son §lpreguntas§r. Las preguntas de un niño al que le quitaron un ojo y que lleva media vida queriendo saber §ocon qué derecho§r.\n\n"
    "Él dice que nos persigue por justicia. Yo digo que nos persigue porque una parte de él §5leyó esos cuadernos y quiso pasar la página§r. El día que lo haga ya no necesitará que nadie le busque el ojo que le falta.\n\n"
    "§7No le digas que estoy aquí. O díselo. Me aburre jugar sola.", LB, fx="lore")
dlg(TORRE, "Iguin: Bajo el sombrero de la Torre",
    acc("Señala con la barbilla la mesa de al lado, donde un funcionario de la Concordia copia registros sin alzar la vista") + I_ +
    "¿Dónde esconderías un libro prohibido? En una biblioteca. ¿Y a una bruja prohibida? §5En la casa de quien la busca.§r\n\n"
    "Llevo tres semanas aquí. El guardia de la puerta me saluda. §bCassian§r me pidió prestada una pluma y me dio las gracias. El §5Gran Canciller Thorne§r pasó a dos pasos, midiendo no sé qué con un astrolabio, y me dijo: «No haga ruido». §7Tres palabras. Las atesoro.§r\n\n"
    "Nadie mira a quien ordena los libros. Es la mejor invisibilidad del mundo, y no necesita ni una gota de tinta.\n\n"
    "Además, este peñasco tiene memoria. Mucho antes de los astrolabios, §cValyria§r fue un nido de dragones. La roca aún respira, ¿la oyes? Alguien cocinaba aquí con un fuego que no era de dragón. §7Pregúntame por el Rey cuando tengas dónde sentarte.",
    [("👑 Háblame de ese Rey", REY, ROJO), ("⚖ ¿Qué tienes contra la Concordia?", LEYES, MORADO)] + BACK, fx="lore")
dlg(OJO, "Iguin: Ojos que no parpadean",
    acc("Se toca el ojo pintado de la máscara. Juraría que ha parpadeado") + I_ +
    "Ah, ya. Un ojo aquí, un ojo allí, y tú has sumado. Todos suman. §7Casi todos se equivocan en la misma cuenta.§r\n\n"
    "La §5Orden del Ojo Ciego§r se tatúa el ojo en la piel, bajo la ropa, donde nadie lo vea. §lYo lo llevo delante.§r Ellos quieren que la verdad la guarden unos pocos escogidos. Yo la vendo a tres monedas, con dibujos. ¿Te parecemos de la misma familia?\n\n"
    "Dicho lo cual… §7compramos la tinta en el mismo sitio.§r Y hay quien, en la Catedral, a tres pasos de Mildr, me ha pedido cierto libro sin dejar nombre. Pagó con una moneda acuñada antes de que existiera el reino.\n\n"
    "¿Quién era? §5Ay, corazón. Si tuviera que delatar a todos los que ven demasiado, no me quedarían clientes.", LB, fx="ojo")
dlg(LEYES, "Iguin: El dueño de la magia",
    acc("Saca de la manga un pergamino con el sello de La Alta Concordia, lo pliega y hace con él un barquito") + I_ +
    "Primero la tuvo el §5Cónclave Celestial§r: hacían llover o no hacían llover, y nadie preguntaba el criterio. Luego vino la §4Fractura§r y el cielo se quedó sin gerente. Durante unos años, unos poquitos, §lla magia fue de quien la encontraba§r. Hubo panaderas que levantaban la masa con un trazo. Hubo parteras que cerraban heridas.\n\n"
    "§7¿Tú has oído hablar de esos años? Claro que no. En los registros pone «Periodo de Desorden».§r\n\n"
    "Después llegaron los que saben contar. Midieron la magia, le pusieron precio, y a la partera le pidieron una licencia. §7No la tenía. Aquel invierno murieron muchas madres, todo perfectamente en regla.§r\n\n"
    "Vaelen Thorne no es malvado. Es peor: §5está convencido de que protege a la gente§r. Cree que el fuego es culpa de quien enseña a encenderlo. Yo creo que es culpa de quien esconde el agua.\n\n"
    "§7Uno de los dos se equivoca. Lo gracioso es que no sé si soy yo.", LB, fx="lore")
dlg(REY, "Iguin: El Rey de las Maldiciones",
    acc("Baja la mecha del candil. La sombra de Iguin en la pared tarda un poco en obedecerla") + I_ +
    "Había una vez, antes del Cónclave, antes de que la palabra «dios» sirviera para algo, un hombre que tenía hambre.\n\n"
    "Nació con dos rostros y cuatro brazos, y su aldea lo llamó monstruo. §7Es el primer error de todos los cuentos.§r Así que él se sentó a la mesa y se comió la aldea. Después el valle. Después la palabra «monstruo», y se la puso de corona. Lo llamaron §4Ryomen Sukuna§r: §cel Rey de las Maldiciones§r.\n\n"
    "No quería tierras. No quería oro ni altares. A quien le ofrecía un trono, le preguntaba a qué sabía. §lPara él, el mundo entero era una despensa§r y su magia, la de un cocinero: §ccortar§r lo que no se mueve, §chendir§r lo que se resiste y, cuando el plato lo merecía, §4encender el horno§r.\n\n"
    "Los del Cónclave bajaron a detenerlo. Bajaron siete. §7Los registros celestes dicen que subieron siete.§r Pero yo he visto el original, y el número está escrito encima de una raspadura.\n\n"
    "§5Dime, ¿tú también oyes que el horno de la planta de abajo hace demasiado ruido?",
    [("🖐 ¿Cómo lo detuvieron?", DEDOS, ROJO)] + LB, fx="rey")
dlg(DEDOS, "Iguin: Los Veinte Sellos",
    acc("Pone las dos manos sobre la mesa, con los dedos muy separados. Los cuenta en voz baja. Parece que le salen más de diez") + I_ +
    "No pudieron matarlo. Ni el hierro ni el rayo ni la plegaria. Así que llamaron a los únicos a los que nadie había invitado: §llos escribas§r.\n\n"
    "Los escribas no pelearon. Lo §odescribieron§r. Durante veinte noches copiaron cada hueso, cada gesto, cada antojo. Y la última noche, cuando el Rey se rio, descubrió que la risa ya no estaba en su boca: §5estaba en la página§r. Lo repartieron en veinte dedos, y cada dedo es un capítulo.\n\n"
    "Ese chico del Gremio, §cYuji§r, se tragó uno. De verdad, de los originales. §7Tiene mala suerte y buen corazón, que es la combinación más cara que existe.§r\n\n"
    "Los míos son otra cosa. Son §ltraducciones§r. Yo no tengo al Rey: tengo su letra. Quien come uno no recibe un huésped, recibe un párrafo. §7Un párrafo muy fuerte. Endurece la piel, ensancha el pecho, y si tragas suficientes te salen… maneras de rey.§r\n\n"
    "¿Que si un libro completo podría levantarse y andar? §5Qué buena pregunta. Guárdala para el último capítulo.",
    [("🔥 ¿Y el libro que está caliente?", HORNO, ROJO)] + LB, fx="rey")
dlg(HORNO, "Iguin: «Horno: Abierto»",
    acc("Retira la tela negra. El libro sin título deja una marca de quemadura en la mesa, con forma de boca") + I_ +
    "Los veinte escribas lo copiaron casi todo. Pero el más joven se guardó una hoja. Una receta. Le pareció un crimen que se perdiera. §7Ya ves: la historia entera del mundo cabe en alguien que no supo tirar un papel.§r\n\n"
    "Esa hoja pasó de mano en mano durante siglos y fue atrayendo a otras, como hacen las hojas. Hoy es esto. En la lengua antigua se titula §c铁魔法：灶·开§r. En la nuestra, §4Horno: Abierto§r.\n\n"
    "Tiene catorce capítulos y §lno se lee con los ojos§r. Cada capítulo pide que §lhagas§r algo: reunir la tinta, vencer al guardián que duerme entre las líneas, ganarte una sombra. Si lo haces bien, la página se te queda en las manos. Si lo haces mal… §7hay una lista de lectores anteriores en la contraportada. Cada vez que la miro es más larga.§r\n\n"
    "§5No lo vendo. Lo presto. Y nunca, hasta hoy, me lo ha devuelto nadie que supiera el final.",
    [("📕 Quiero leerlo.", HUB, ORO), ("🩸 ¿Cuál es el truco?", PRECIO, ORO)] + LB, fx="horno")
dlg(SOMBRAS, "Iguin: Las Diez Sombras",
    acc("Junta las manos delante del candil. En la pared aparecen dos perros. Iguin separa las manos; los perros se quedan") + I_ +
    "Un juego de niños, ¿verdad? Pues hubo una familia que lo jugó tan en serio que las sombras empezaron a tener hambre.\n\n"
    "Diez bestias. Los §fperros§r vienen con solo llamarlos: el perro siempre quiere creer en ti. Las otras te exigen §lque las venzas§r. El §bNue§r trae la tormenta; el §bSapo§r, la paciencia; la §bGran Serpiente§r, el silencio; el §bElefante§r, el diluvio. El §bConejo§r no asusta a nadie hasta que son cien. El §bCiervo§r cura. El §bBuey§r no sabe torcer, y el §bTigre§r solo acude a los entierros.\n\n"
    "Y luego está la décima. §4Mahoraga.§r La rueda de ocho radios. Cada golpe que no la mata le enseña a que el siguiente no le duela. §7En esa familia la llamaban para una sola cosa: para no morir solos.§r\n\n"
    "El Rey la conoció. La miró pelear, dicen, y por primera vez en su vida §5tomó apuntes§r. Por eso está en este libro.", LB, fx="sombras")
dlg(PRECIO, "Iguin: El precio",
    acc("Por primera vez, la máscara te mira de frente. La voz es la misma, amable, pero la sala está más fría") + I_ +
    "Por fin alguien pregunta. §7Los demás solo dicen «¿cuánto cuesta?», que no es lo mismo.§r\n\n"
    "No quiero tu alma. ¿Qué haría yo con ella? No tengo estanterías. Lo que quiero es sencillo: §lquiero que sepas§r. Que una persona de Valdoria, una sola, tenga en las manos todo lo que nos prohibieron… y que entonces elija.\n\n"
    "Si eliges bien, Thorne tendrá que tragarse sus licencias una por una. Si eliges mal, diré que me equivoqué contigo y volveré a la feria con mi maleta. §5En ambos casos habré aprendido algo.§r\n\n"
    "Una advertencia, porque me caes bien: los §cdedos§r cambian a quien los come. La piel se te hará dura, sí. §7También los abrazos se notan menos.§r Nadie te obliga a tragártelos. Yo te los daré. §lLo que hagas con ellos ya no está escrito.",
    [("📕 Acepto el riesgo.", HUB, ORO)] + LB, fx="intimo")

# ================= CAPITULOS =================
def S(sp, lv): return ("s", sp, lv)
NOM = {"jie": "Desmembrar (Jie)", "ba": "Hendir (Ba)", "grid_slash": "Cuadrícula de Tajos", "slash_infinity": "Tajo Infinito", "zero_jie": "Jie Cero",
       "world_slash": "Tajo que Parte el Mundo", "malevolent_shrine": "Santuario Malévolo", "hollow_wicker_basket": "Cesta de Mimbre Hueca", "zao_kai": "Horno: Abierto",
       "ten_shadows": "Las Diez Sombras", "shadow_dogs": "Contrato: Perros Divinos", "shadow_nue": "Contrato: Nue", "shadow_toad": "Contrato: Sapo",
       "shadow_great_serpent": "Contrato: Gran Serpiente", "shadow_max_elephant": "Contrato: Elefante", "shadow_rabbit_escape": "Contrato: Conejos",
       "shadow_round_deer": "Contrato: Ciervo", "shadow_piercing_ox": "Contrato: Buey", "shadow_tiger_funeral_white": "Contrato: Tigre Fúnebre"}
OBJN = {"kiseru": ("Kiseru del Rey", "Restaura el maná con cada calada."), "sukuna_school_chestplate": ("Uniforme del Huésped", "Lo llevó un chico con buen corazón."),
        "sukuna_school_leggings": ("Pantalón del Huésped", "Todavía huele a pelea de patio."), "hiten": ("Hiten, el Tridente", "Quien lo empuña olvida el suelo. Gasta maná al volar."),
        "sukuna_white_chestplate": ("Kimono Blanco del Rey", "Ni una mancha. Eso es lo inquietante."), "sukuna_white_leggings": ("Hakama Blanco del Rey", "Hecho para caminar sobre escombros."),
        "adaptation_wheel": ("Rueda de la Adaptación", "Gira con cada herida. Va en la ranura de cabeza."), "black_flash": ("Destello Negro", "Clic derecho: devuelve un dedo tragado."),
        "sukuna_finger": ("Dedo del Rey (traducción)", "Comerlo cambia la carne. Nadie te obliga."), "sukuna_haori": ("Manto Negro del Rey", "La prenda de quien no tuvo frío jamás."),
        "sukuna_heian_leggings": ("Hakama de la Era Antigua", "Anterior al Cónclave."), "kamutoke": ("Kamutoke, el Rayo", "Señala, y el cielo obedece."),
        "sokushinbutsu": ("Momia del Monje Vivo", "Solo se puede comer una. Con respeto."), "origins_helmet": ("Rostro del Cuerpo Original", "Una cara que sobró."),
        "origins_chestplate": ("Torso del Cuerpo Original", "Cuatro mangas. Cuéntalas."), "finger_pouch": ("Bolsa de los Veinte Dedos", "Úsala sobre una criatura viva, lejos de Valdoria.")}

HECH = ["minecraft:witch", "minecraft:evoker", "minecraft:illusioner", "irons_spellbooks:necromancer", "irons_spellbooks:archevoker", "irons_spellbooks:cultist", "irons_spellbooks:pyromancer",
        "irons_spellbooks:cryomancer", "irons_spellbooks:apothecarist", "irons_spellbooks:magehunter_vindicator", "valoria:sorcerer", "valoria:necromancer", "gtbcs_geomancy_plus:geomancer",
        "traveloptics:aquamancer", "traveloptics:fading_mage", "cataclysm:nameless_sorcerer", "born_in_chaos_v1:missioner", "born_in_chaos_v1:spirit_guide", "iceandfire:dread_lich", "eeeabsmobs:corpse_warlock", "eeeabsmobs:immortal_shaman"]
ILL = ["minecraft:pillager", "minecraft:vindicator", "minecraft:evoker", "minecraft:ravager", "minecraft:illusioner", "irons_spellbooks:magehunter_vindicator", "irons_spellbooks:archevoker"]
JEFES = ["minecraft:wither", "minecraft:warden", "minecraft:ender_dragon", "minecraft:elder_guardian", "cataclysm:ender_guardian", "cataclysm:ignis", "cataclysm:netherite_monstrosity", "cataclysm:the_harbinger",
         "cataclysm:the_leviathan", "cataclysm:ancient_remnant", "cataclysm:maledictus", "cataclysm:scylla", "bosses_of_mass_destruction:gauntlet", "bosses_of_mass_destruction:lich",
         "bosses_of_mass_destruction:obsidilith", "bosses_of_mass_destruction:void_blossom", "block_factorys_bosses:infernal_dragon", "block_factorys_bosses:kraken", "block_factorys_bosses:sandworm",
         "block_factorys_bosses:underworld_knight", "block_factorys_bosses:yeti", "soulsweapons:accursed_lord_boss", "soulsweapons:draugr_boss", "soulsweapons:night_shade", "soulsweapons:returning_knight",
         "soulsweapons:moonknight", "soulsweapons:chaos_monarch", "soulsweapons:day_stalker", "soulsweapons:night_prowler", "mowziesmobs:ferrous_wroughtnaut", "mowziesmobs:frostmaw", "mowziesmobs:umvuthi",
         "irons_spellbooks:dead_king", "irons_spellbooks:fire_boss", "eeeabsmobs:immortal", "eeeabsmobs:nameless_guardian", "traveloptics:the_nightwarden", "traveloptics:aqua_grandmaster",
         "traveloptics:voidshelf_golem", "traveloptics:enraged_dead_king", "gtbcs_geomancy_plus:geo_grandmaster", "iceandfire:hydra", "iceandfire:gorgon", "legendary_monsters:ancient_guardian",
         "legendary_monsters:frostbitten_golem", "legendary_monsters:overgrown_colossus", "legendary_monsters:skeletosaurus", "legendary_monsters:withered_abomination", "legendary_monsters:posessed_paladin",
         "legendary_monsters:warped_fungussus", "legendary_monsters:cloud_golem", "legendary_monsters:dune_sentinel", "legendary_monsters:endersent", "legendary_monsters:shulker_mimic", "legendary_monsters:lava_eater"]

C = []
def cap(tomo, tit, resumen, obj, oferta, ok, prem, xp, items=None, pista=""):
    C.append(dict(tomo=tomo, tit=tit, res=resumen, obj=obj, oferta=oferta, ok=ok, prem=prem, xp=xp, items=items, pista=pista))
T1, T2, T3, T4 = "Tomo I · Tinta", "Tomo II · Filo", "Tomo III · Sombra", "Tomo IV · Carne"

cap(T1, "La primera página",
 "Derrota a 15 hechiceros hostiles (brujas, evocadores, nigromantes, piromantes...) y roba la sombra de tinta de tres sabios hablando con ellos: Qifrey, en el Gremio; el Sumo Sacerdote Mildr, en la Catedral; y el Arcano Cassian, aquí en la Torre.",
 [dict(k="Hechiceros hostiles", n=15, t="kill", ids=HECH), dict(k="Sombra de Qifrey", n=1, t="habla", npc="qifrey"), dict(k="Sombra de Mildr", n=1, t="habla", npc="mildr"), dict(k="Sombra de Cassian", n=1, t="habla", npc="cassian")],
 acc("Abre el libro por el principio. La primera página está en blanco") + I_ +
 "No te está ignorando. §7Es tímida.§r La primera página de «Horno: Abierto» solo se escribe con §ltinta que haya pensado§r. Y en Eldoria hay tres personas que piensan más de lo que les conviene.\n\n"
 "Habla con §bQifrey§r, que finge que no odia. Con §6Mildr§r, que finge que no duda. Con §bCassian§r, que finge que duerme. No tienes que robarles nada: basta con que estés cerca con este libro. §5Su sombra vendrá sola, por curiosidad.§r\n\n"
 "Y por el camino, limpia los márgenes: §e15 hechiceros§r de los que usan mal lo poco que saben. §7Me da vergüenza ajena que nos confundan.",
 acc("Las tres sombras se escurren desde tus manos hasta el papel. La página se llena sola, con una letra que parece hecha a cuchillo") + I_ +
 "Mira qué obedientes. La de Cassian ha pedido perdón al entrar. La de Mildr rezaba. La de Qifrey… §7la de Qifrey ha intentado leer la página siguiente.§r\n\n"
 "Ahora el libro te conoce, y ya puede enseñarte. Empezaremos por no morir: la §5Cesta de Mimbre Hueca§r, el único plato del recetario que sirve para que §ono te cocinen a ti§r. Y esto, para pensar despacio.",
 ["kiseru", S("hollow_wicker_basket", 1)], 1500)
cap(T1, "Tinta de abismo",
 "Lleva a Iguin 16 sacos de tinta luminosa, 6 fragmentos de eco y 16 libros para mezclar la tinta del segundo capítulo.",
 None,
 acc("Saca un tintero vacío. Al ponerlo boca abajo cae una sola gota, que se niega a tocar la mesa") + I_ +
 "Problema de intendencia. El segundo capítulo es glotón: se bebe la tinta corriente y la escupe en verso libre.\n\n"
 "Necesito §e16 tintas luminosas§r, de las que sangran los calamares donde no llega el sol. §e6 fragmentos de eco§r de las ciudades antiguas, para que la tinta recuerde lo que oye. Y §e16 libros§r en los que equivocarme. §7Me equivoco mucho. Es la única forma de aprender que no han prohibido.§r\n\n"
 "Cuidado con los ecos: allí abajo vive algo ciego. §5No te ofendas si no te devuelve el saludo.",
 acc("Machaca, mezcla, sopla. La tinta hierve en frío. Iguin moja la uña y traza una sola línea en el aire; la estantería de enfrente se separa en dos mitades perfectas, sin ruido") + I_ +
 "Uy. §7Eso era patrimonio.§r\n\n"
 "Acabas de ver §cDesmembrar§r. En la lengua antigua, §cJie§r. El corte para lo que no se resiste: la piedra, la carne muerta, las certezas. El Rey lo usaba como tú usas un cuchillo para el pan. §lEmpieza por el pan, te lo ruego.§r",
 [S("jie", 3)], 1800, items=[("minecraft:glow_ink_sac", 16), ("minecraft:echo_shard", 6), ("minecraft:book", 16)])
cap(T1, "El Escriba sin Ojos",
 "Abate a 25 monstruos durante la noche y vence al Escriba sin Ojos. Usa la Página Sellada (clic derecho) de noche, a cielo abierto y lejos de Valdoria.",
 [dict(k="Monstruos abatidos de noche", n=25, t="kill", cond="noche"), dict(k="El Escriba sin Ojos", n=1, t="ritual", g="escriba")],
 acc("Arranca una página del libro con una delicadeza terrible. La página se retuerce entre sus dedos") + I_ +
 "Los veinte escribas que encerraron al Rey no se jubilaron, ¿sabes? Se quedaron dentro para vigilar la letra. Este fue el primero. Copió los ojos del Rey con tanta fidelidad que §7se quedó sin los suyos§r.\n\n"
 "Llévate la §5Página Sellada§r a un lugar abierto, §lde noche§r, lejos de las murallas. Rómpela y saldrá. Tres consejos de lectora:\n\n"
 "§5·§r Cuando la tinta forme un círculo §lbajo tus pies, muévete§r.\n§5·§r Cuando llame a sus renglones, §lbórralos primero§r: mientras quede uno en pie, él no sangra.\n§5·§r No puedes tumbarlo de un golpe. §7Nadie termina un libro de un golpe.§r\n\n"
 "Antes, pasa unas cuantas noches fuera: §e25 criaturas§r, para que la oscuridad se acostumbre a tu nombre.",
 acc("La Página Sellada vuelve al libro. Donde había un retrato de un hombre sin ojos ahora hay una silla vacía") + I_ +
 "¿Dijo algo al final? Todos dicen algo. …«Gracias». Ya. §7Llevaba mil años corrigiendo la misma línea.§r\n\n"
 "Se ha dejado el pupitre y su mejor lección: el corte que no va de un lado a otro, sino en §ctodas las direcciones a la vez§r. Y ropa de estudiante. §5Porque ya lo eres. Mis felicitaciones: estás oficialmente fuera de la ley.",
 [S("grid_slash", 3), "sukuna_school_chestplate", "sukuna_school_leggings"], 2500)

cap(T2, "Los que cortan primero",
 "Abate a 20 criaturas usando la magia del Rey (hechizos de este libro) y a otras 15 sin llevar nada puesto en el pecho.",
 [dict(k="Abatidos con la magia del Rey", n=20, t="kill", cond="magia"), dict(k="Abatidos sin peto", n=15, t="kill", cond="sinpeto")],
 acc("Te pincha el peto con una uña. Suena a hojalata") + I_ +
 "Segundo tomo. Aquí se acaba la teoría.\n\n"
 "El Rey jamás se puso una armadura. No por valiente: §lpor aburrimiento§r. Decía que quien sabe que puede recibir un golpe corta mal, porque corta pensando en el golpe.\n\n"
 "Así que: §e15 enemigos sin peto§r. El pecho al aire. §7Abrígate la garganta, eso sí.§r Y §e20 con la magia que ya te he prestado§r. No la guardes en el cajón: la tinta que no se usa se seca, y la tinta seca se enfada.\n\n"
 "§7Escribe los pergaminos en tu grimorio, en una mesa de inscripción; si los lees del rollo, se gastan. ¿No tienes grimorio? La licencia la da Thorne. Lo sé. A mí también me duele.",
 acc("Te da la vuelta a la mano y mira la palma, como una adivina. Hay una línea nueva") + I_ +
 "Ya no aprietas los dientes al cortar. Bien. Entonces te toca el hermano mayor.\n\n"
 "§cHendir.§r §cBa.§r Desmembrar corta siempre igual, le da lo mismo una puerta que un rey. Hendir §lpregunta§r. Toca al otro, mide cuánto aguanta y le da exactamente eso, §oy una pizca más§r. §7Es el hechizo más educado que conozco. Y el que menos me gusta ver.",
 [S("ba", 3)], 2800)
cap(T2, "La sed del tridente",
 "Lleva a Iguin 1 corazón del mar, 48 cristales de prismarina y 1 tridente (da igual lo gastado que esté).",
 None,
 acc("Despliega un mapa del fondo del mar. Está mojado. Lleva mojado, dice, cuatrocientos años") + I_ +
 "El Rey tuvo un tridente. §bHiten.§r Se lo quitó a un dios del agua que no volvió a necesitarlo. Quien lo empuña §lno pisa el suelo§r, porque el suelo es para los que caen.\n\n"
 "Se perdió bajo el Mar de las Brumas, y no pienso bucear con este sombrero. Pero los objetos son como las palabras: si reúnes las letras adecuadas, §5la palabra aparece§r.\n\n"
 "Tráeme un §ecorazón del mar§r, §e48 cristales de prismarina§r y un §etridente§r corriente, de los que llevan los ahogados. §7Pídeselo con firmeza. No lo sueltan por las buenas.",
 acc("Coloca las piezas en círculo y lee en voz alta una lista de naufragios. Al séptimo nombre, el tridente viejo se resquebraja y de dentro sale otro, brillante, chorreando agua que huele a tormenta") + I_ +
 "Cógelo tú. §lNo, por ahí no.§r Bien.\n\n"
 "Mientras lo sostengas, el aire te hará de escalera, y se cobrará en maná cada escalón. §5Vigila la reserva: la gravedad no tiene sentido del humor.§r\n\n"
 "§7Y si ves a una señora furiosa hecha de olas preguntando por él, tú y yo no nos conocemos.",
 ["hiten"], 3000, items=[("minecraft:heart_of_the_sea", 1), ("minecraft:prismarine_crystals", 48), ("minecraft:trident", 1)])
cap(T2, "La Doncella de los Mil Cortes",
 "Abate a 15 illagers (saqueadores, vindicadores, evocadores o devastadores) y vence a la Doncella de los Mil Cortes. Rompe su página a cielo abierto en un lugar alto: altura 110 o más.",
 [dict(k="Illagers", n=15, t="kill", ids=ILL), dict(k="La Doncella de los Mil Cortes", n=1, t="ritual", g="doncella")],
 acc("Esta página no quiere salir. Iguin tiene que convencerla en voz baja") + I_ +
 "La segunda guardiana. Era costurera. Le encargaron copiar los cortes del Rey y pensó que coser y cortar eran la misma cosa vista desde lados distintos. §7Tenía razón. Fue lo último que tuvo.§r\n\n"
 "Solo baja §lcerca del cielo§r: sube a una cumbre, donde el aire pique, y rompe la página allí. A diferencia del Escriba, ella no marca un círculo: §lmarca varios, y te corta la salida§r. No corras en línea recta, que es justo como cose.\n\n"
 "Y si te sobran ganas, hay partidas de §eillagers§r quemando bibliotecas de pueblo. §e15§r me parecen un número pedagógico.",
 acc("Un hilo rojo sale de tu manga y vuelve solo al lomo del libro. Iguin le hace un nudo") + I_ +
 "Cosida. Descansa, compañera.\n\n"
 "Te deja dos puntadas. §cJie Cero§r: el corte sin distancia, el que llega antes de haber salido. Y §cTajo Infinito§r, que es exactamente lo que parece y por lo que te pido que no estornudes mientras lo lanzas.\n\n"
 "El kimono blanco es del propio Rey. §5Fíjate: ni una mancha. En todos los grabados aparece rodeado de ruinas, y ni una mancha.",
 [S("zero_jie", 3), S("slash_infinity", 5), "sukuna_white_chestplate", "sukuna_white_leggings"], 3500)

cap(T3, "Un juego de manos",
 "Abate a 40 monstruos en la oscuridad, bajo techo y sin luz (cuevas, criptas, minas), y habla en el Gremio con Satoru Gojō y con Toji Fushiguro.",
 [dict(k="Abatidos en la oscuridad", n=40, t="kill", cond="oscuro"), dict(k="Sombra de Satoru Gojō", n=1, t="habla", npc="gojo"), dict(k="Sombra de Toji Fushiguro", n=1, t="habla", npc="toji")],
 acc("Apaga el candil. En la oscuridad, la voz de Iguin suena exactamente a tu espalda") + I_ +
 "Tercer tomo. Hasta ahora has cortado. Ahora vas a §ltener compañía§r.\n\n"
 "Las sombras no obedecen a los que les tienen miedo ni a los que presumen de no tenerlo. Hay que pasar tiempo con ellas. §e40 criaturas en la oscuridad§r: una cueva, una cripta, lo que tengas a mano. §7Sin antorchas. Sería de mala educación.§r\n\n"
 "Y visita a dos caballeros del Gremio. §bSatoru Gojō§r, que brilla tanto que §lno tiene sombra§r, y §8Toji Fushiguro§r, que tiene tan poco maná que §les casi todo sombra§r. Entre los dos hay una historia que termina mal. §5Necesito el hueco que hay en medio.",
 acc("Iguin junta tus manos con las suyas, delante del candil. En la pared, dos perros levantan las orejas") + I_ +
 "Quietos. Quietos… §fHola.§r\n\n"
 "La sombra de Gojō ha venido corriendo, pobrecita, nunca la saca de paseo. La de Toji me ha pedido un adelanto.\n\n"
 "Tres contratos. Los §fPerros§r ya son tuyos: llámalos y vendrán. El §bNue§r y el §bSapo§r tienes que §lvencerlos§r: la primera vez que los llames saldrán a probarte. §7Pierdes y se van. Ganas y se quedan para siempre. Ojalá la gente fuera tan clara.",
 [S("shadow_dogs", 10), S("shadow_nue", 10), S("shadow_toad", 10)], 3800)
cap(T3, "El que doma y el domado",
 "Vence en su prueba a 2 shikigamis: lanza el contrato del Nue y el del Sapo, derrótalos y serán tuyos. (Los Perros no cuentan.)",
 [dict(k="Shikigamis domados", n=2, t="doma")],
 acc("Dibuja en el suelo un círculo de tiza y se sienta fuera de él") + I_ +
 "Este capítulo es corto. Una sola línea: §o«Que te reconozcan».§r\n\n"
 "Busca un lugar §lamplio y abierto§r y lanza el contrato. La bestia saldrá para matarte, así que por favor no lo hagas en mi biblioteca. §7Ni en la plaza. Ni delante de Mildr, que bastante tiene.§r\n\n"
 "El §bNue§r golpea desde arriba y trae el rayo; no te quedes en el agua. El §bSapo§r parece torpe hasta que te atrapa con la lengua. §e2 domados§r y vuelves.\n\n"
 "§7El maná manda: si se te acaba, se van. Y si gastas un pergamino, pídeme otra copia. No me enfado. Mucho.",
 acc("Algo enorme se posa en el tejado de la Torre. Desde el patio, un guardia grita. Iguin sirve el té") + I_ +
 "¿Es el tuyo? Dile que no se coma las gárgolas.\n\n"
 "Te he visto la cara al entrar. §lNo parecías alguien que ha ganado. Parecías alguien a quien han elegido.§r Recuerda esa diferencia cuando llegues al último tomo, porque el Rey no la entendió nunca.\n\n"
 "Tres contratos más. La §bSerpiente§r, el §bElefante§r y los §bConejos§r. §5De los conejos no te rías. Todos se ríen. Un rato.",
 [S("shadow_great_serpent", 10), S("shadow_max_elephant", 10), S("shadow_rabbit_escape", 10)], 4200)
cap(T3, "Ofrenda para un entierro",
 "Lleva a Iguin 3 calaveras de esqueleto wither, 8 lágrimas de ghast y 2 tótems de la inmortalidad para el entierro de las sombras.",
 None,
 acc("Ha cubierto los espejos de la biblioteca con telas negras. Hay una vela encendida por cada estantería") + I_ +
 "Las tres sombras que faltan son tristes. El §bCiervo§r cura porque no pudo curar. El §bBuey§r embiste porque no llegó a tiempo. El §bTigre§r solo aparece §lcuando hay un funeral§r. Así que vamos a celebrar uno.\n\n"
 "§e3 calaveras§r de los caballeros marchitos del Infierno. §e8 lágrimas de ghast§r, que lloran sin saber por qué. §e2 tótems§r de los que engañan a la muerte: §7hoy no la vamos a engañar, hoy le vamos a pagar lo que se le debe§r.\n\n"
 "¿De quién es el entierro? §5De la persona que eras cuando abriste el libro. ¿O pensabas que seguía por ahí?",
 acc("La ceremonia es breve. Iguin lee unas líneas en una lengua que no conoces y, sin embargo, se te hace un nudo en la garganta. Al terminar, tres sombras más grandes que la sala se inclinan ante ti") + I_ +
 "Ya está. Ya puedes llorar o merendar, según tu religión.\n\n"
 "Nueve sombras tienes ahora. §cSolo queda una.§r Y no la puedo meter en un pergamino suelto, porque la última vez que lo intentaron §7no quedó nadie para guardar el pergamino§r.",
 [S("shadow_round_deer", 10), S("shadow_piercing_ox", 10), S("shadow_tiger_funeral_white", 10)], 4500,
 items=[("minecraft:wither_skeleton_skull", 3), ("minecraft:ghast_tear", 8), ("minecraft:totem_of_undying", 2)])
cap(T3, "La Bestia de la Rueda Rota",
 "Doma en total a 4 shikigamis (los Perros no cuentan) y vence a la Bestia de la Rueda Rota. Rompe su página de noche, a cielo abierto y a más de mil bloques de Valdoria.",
 [dict(k="Shikigamis domados en total", n=4, t="doma"), dict(k="La Bestia de la Rueda Rota", n=1, t="ritual", g="bestia")],
 acc("Iguin no se sienta. Mantiene la mano apoyada en el libro, como quien sujeta a un perro grande") + I_ +
 "El tercer guardián no era escriba. Era un copista de bestias que intentó dibujar la §4Rueda de Ocho Radios§r. Le salió bien el animal y mal la rueda. §7Imagínate algo que intenta adaptarse y no sabe a qué.§r\n\n"
 "Vete lejos. §lMás de mil pasos de la capital§r, de noche, a cielo abierto. Y escúchame, que esto sí es importante:\n\n"
 "§cSi la golpeas siempre igual, aprende.§r Tres tajos seguidos del mismo hechizo y el cuarto le hará cosquillas. §lAlterna.§r Espada, hechizo, sombra, flecha, un zapato si hace falta. §5La rueda solo odia una cosa: la imaginación.§r\n\n"
 "Y no vayas solo. Que te acompañen §e4 sombras domadas§r. §7Los humanos también valen.",
 acc("Cuando entras, el libro se abre solo. En la doble página central, una rueda de ocho radios gira despacio. Esta vez, completa") + I_ +
 "La has arreglado. ¿Te das cuenta? Mil años dando vueltas en falso, y bastó con que alguien §lno repitiera el mismo golpe§r. Voy a escribirlo en algún sitio.\n\n"
 "§5Las Diez Sombras§r, enteras, en un solo hechizo. Con el §4General§r incluido. No te he dicho su nombre en voz alta y no pienso hacerlo. Está en el centro de la rueda. §lNo lo llames para presumir.§r\n\n"
 "Y la §6Rueda§r, para tu cabeza. §7Nostradamus sabe abrir el hueco, si todavía no lo tienes. Dile que vas de parte de nadie.",
 [S("ten_shadows", 10), "adaptation_wheel"], 5500)

cap(T4, "El inquilino",
 "Habla con Yuji Itadori en el Gremio y con Aquel que Todo lo Ve en la Catedral, y derrota a 3 jefes del mundo distintos (Wither, Guardián, Ignis, el Liche, el Rey Muerto...). Cuenta también si los vences en grupo y estás cerca.",
 [dict(k="Sombra de Yuji Itadori", n=1, t="habla", npc="yuji"), dict(k="Sombra de Aquel que Todo lo Ve", n=1, t="habla", npc="todo lo ve"), dict(k="Jefes del mundo distintos", n=3, t="jefes", ids=JEFES)],
 acc("El último tomo no tiene letras en la cubierta. Tiene piel. Iguin lo toca con guantes") + I_ +
 "Aquí termina el recetario y empieza §lel cocinero§r. Tomo IV. Carne.\n\n"
 "Quiero que hables con §cYuji§r. Que lo mires bien. Eso es lo que pasa cuando alguien se traga un original sin leer el prólogo. §7Sigue siendo amable. Me parece la magia más difícil de toda Eldoria.§r Y luego, con §5el que todo lo ve§r, el de las columnas de la Catedral. Estuvo allí la noche de los veinte escribas. No te lo dirá. §5Su sombra, quizá.§r\n\n"
 "Después, busca §e3 grandes bestias§r, tres distintas, de esas que tienen nombre y salón propio. El Rey no se sentaba a la mesa con desconocidos.",
 acc("Iguin escucha las dos sombras a la vez, una en cada oído. Por debajo de la máscara, algo cae y mancha la página. Podría ser tinta") + I_ +
 "La de Yuji ha preguntado si estabas bien. §7Eso ha sido todo. Llevaba al Rey de las Maldiciones agarrado del cuello, y ha preguntado por ti.§r\n\n"
 "La otra no ha dicho nada. Se ha limitado a §5contar mis dedos§r. No me ha gustado cómo se paraba al final.\n\n"
 "Toma. §cCinco dedos.§r Y el §8Destello Negro§r, que es la otra mitad del regalo: si te arrepientes, te los §ldevuelve§r uno a uno. Te lo doy el mismo día a propósito. §5Yo sí te enseño dónde está el agua.",
 [("n", "sukuna_finger", 5), "black_flash", "sukuna_haori", "sukuna_heian_leggings"], 6000)
cap(T4, "Horno: Abierto",
 "Baja al Nether y abate allí a 25 blazes, 10 esqueletos wither y 5 ghasts.",
 [dict(k="Blazes en el Nether", n=25, t="kill", ids=["minecraft:blaze"], cond="nether"), dict(k="Esqueletos wither en el Nether", n=10, t="kill", ids=["minecraft:wither_skeleton"], cond="nether"), dict(k="Ghasts en el Nether", n=5, t="kill", ids=["minecraft:ghast"], cond="nether")],
 acc("Por las rendijas del libro sale luz naranja. La mesa ha empezado a humear. Iguin aparta la tetera, por si acaso") + I_ +
 "Aquí está. La hoja que robó el escriba joven. El plato que da nombre al menú.\n\n"
 "El Rey cortaba por costumbre. Pero cuando algo §lde verdad§r le gustaba, cuando un adversario merecía sus respetos, dejaba el cuchillo, abría la palma y decía una sola palabra. §4Y se hacía de día.§r\n\n"
 "Nadie enciende un horno sin leña. Baja al Infierno y tráeme calor: §e25 blazes, 10 caballeros marchitos y 5 ghasts§r. Que sea allí, entre las brasas; §7el fuego congelado no sirve, y el de este mundo está aguado§r.\n\n"
 "§5Lleva algo contra las quemaduras. Lo digo como librera: el papel no perdona.",
 acc("Soplas sobre la página, como ella te indica. La letra se pone al rojo. Por un momento en la biblioteca hace verano, y en la ventana amanece por el lado equivocado") + I_ +
 "§4Horno: Abierto.§r\n\n"
 + acc("Iguin se ha quedado muy quieta. Cuando habla, ya no juega") + I_ +
 "Perdona. Es la primera vez que lo veo encendido. Llevo buscándolo desde que tenía cara.\n\n"
 "Ese fuego se come lo que quiera que le señales. §lSeñala con cuidado.§r Te doy también a §6Kamutoke§r, el rayo de su mano izquierda, y otros §ccinco dedos§r. Ya son diez. §7La mitad de un rey. Dicen que es la mitad que todavía escucha.",
 [S("zao_kai", 5), "kamutoke", ("n", "sukuna_finger", 5)], 7000)
cap(T4, "El Carcelero de la Carne",
 "Abate a 40 criaturas con la magia del Rey y vence al Carcelero de la Carne. Rompe su página en el Nether, en una sala amplia. Lleva compañía.",
 [dict(k="Abatidos con la magia del Rey", n=40, t="kill", cond="magia"), dict(k="El Carcelero de la Carne", n=1, t="ritual", g="carcelero")],
 acc("Iguin te ofrece asiento. Eso no lo había hecho nunca") + I_ +
 "El último guardián no copió nada. Fue quien §lcerró el libro§r. Se sentó encima y no se ha levantado. A estas alturas ya no distingue si vigila al Rey o si lo §oimita§r.\n\n"
 "Está abajo, donde arde la piedra. Rompe la página en el §cInfierno§r, en un sitio ancho. Hace todo lo que hacían los otros, y algo peor: §lcierra su santuario§r. Cuando oigas la campana, §lcorre hacia él, no te alejes§r. §7Dentro del círculo duele. Fuera, no queda quien se queje.§r\n\n"
 "Hazle sentir su propia lengua: §e40 criaturas§r con la magia del Rey, para que se entere de que vas.\n\n"
 "§5Y trae a alguien en quien confíes. No por la pelea. Por si vuelves distinto y hace falta que te lo digan.",
 acc("La biblioteca está vacía. Iguin ha mandado a todos a casa. Sobre la mesa hay dos tazas") + I_ +
 "Has vuelto igual. §7Lo he comprobado tres veces mientras subías la escalera.§r\n\n"
 "El §4Santuario Malévolo§r: su cocina entera, desplegada sobre el mundo. Todo lo que esté dentro es ingrediente. §lTodo.§r También tus amigos, si no miras. La §5Momia del Monje§r, que se dejó morir despacio para que un cuerpo aguantara lo que ningún cuerpo aguanta. Y los §cdiez dedos que faltaban§r. Veinte.\n\n"
 + acc("Aparta su taza. No ha bebido") + I_ +
 "Con esto podrías parar aquí. Lo tienes casi todo. Yo diría que te lo pensaras.\n\n§5Pero ambos sabemos que falta un capítulo. Bueno. Lo sé yo, y lo sabe el libro.",
 [S("malevolent_shrine", 1), "sokushinbutsu", ("n", "sukuna_finger", 10)], 9000)
cap(T4, "El Rey de las Maldiciones",
 "Lleva la Bolsa de los Veinte Dedos a un lugar abierto de Eldoria (ni Nether ni otros mundos) y lejos de Valdoria, úsala sobre cualquier criatura viva y derrota a Ryomen Sukuna. Puedes ir en grupo.",
 [dict(k="Ryomen Sukuna", n=1, t="sukuna")],
 acc("El libro está cerrado y, aun así, se oye a alguien masticar") + I_ +
 "¿Recuerdas tu pregunta? §o¿Podría un libro completo levantarse y andar?§r\n\n"
 "Veinte capítulos. Un monje. Una boca. §4Sí.§r\n\n"
 "Los escribas no cometieron ningún error. Lo cometí yo: §llo he traducido demasiado bien§r. Si se queda ahí dentro, acabará por abrir la cubierta él solo, y no elegirá un descampado. Elegirá una ciudad con hambre.\n\n"
 "Así que elígelo tú. En esta bolsa va todo él. Llévala §lmuy lejos de Valdoria§r, a campo abierto, y úsala §lsobre un ser vivo§r. Él aparecerá al lado. §7Una gallina sirve. Discúlpate con la gallina.§r\n\n"
 "Tiene cuatro brazos; quítaselos. Aprende de cada golpe; no te repitas. Si levanta su santuario, la §5Cesta de Mimbre§r es lo único que lo aguanta. §7Por eso fue lo primero que te enseñé. Yo ya sabía dónde acababa esto.§r\n\n"
 "§lLleva a todos los que tengas.§r Él nunca llevó a nadie. §5Es lo único que nunca aprendió.",
 acc("La máscara de Iguin está sobre la mesa. Ella está de espaldas, mirando por la ventana. No se gira") + I_ +
 "Lo he notado. Aquí también. Todas las páginas han soltado el aire a la vez.\n\n"
 "¿Sabes lo último que hizo? El libro lo ha apuntado. §lSe rio.§r No de ti. Creo que es la primera vez que alguien le lleva la contraria hasta el final. Te ha dejado su último corte, §4el que Parte el Mundo§r, escrito de su puño y letra. §7Con una falta de ortografía. Me he echado a llorar por una falta de ortografía.§r\n\n"
 "Y yo te he recopiado todo lo demás en su forma más alta. Ya no hay nada en «Horno: Abierto» que no sepas.\n\n"
 "§5Vuelve a hablar conmigo cuando quieras. Me gustaría decirte una cosa, y necesito un momento para ponerme la cara.",
 [S("world_slash", 10), S("jie", 10), S("ba", 10), S("grid_slash", 10), S("zero_jie", 10), S("slash_infinity", 10), S("zao_kai", 10), S("hollow_wicker_basket", 10), "origins_helmet", "origins_chestplate"], 12000)
assert len(C) == 14

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV"]
def nomprem(p):
    if isinstance(p, str): return OBJN[p][0]
    if p[0] == "s": return NOM[p[1]] + (" (nv. %d)" % p[2])
    return "%d × %s" % (p[2], OBJN[p[1]][0])
def pista(c):
    l = [("§5·§r §f%s §7(%d)" % (o["k"], o["n"])) for o in c["obj"]] if c["obj"] else []
    return "\n".join(l)

HUB_OPTS = []
CONF = {}
for k, c in enumerate(C):
    q = QID[k]; ofr = 10570 + 2 * k; acp = ofr + 1; est = 10600 + k
    nombre = "Horno Abierto %s: %s" % (ROM[k], c["tit"])
    avq = [(CANSTART, q)] + ([(AFTER, QID[k - 1])] if k else [])
    dlg(ofr, "Iguin: " + c["tit"], c["oferta"] + "\n\n§8%s · Capítulo %s de XIV§r\n§8Recompensa: §6%s" % (c["tomo"], ROM[k], "§8, §6".join(nomprem(p) for p in c["prem"])),
        [("✒ Escribe mi nombre en la página.", acp, ORO), ("◀ Déjame pensarlo", HUB, GRIS)], fx="oferta", avq=avq)
    dlg(acp, "Capítulo aceptado: " + c["tit"], acc("Iguin moja la pluma y apunta tu nombre en el margen. Escuece un poco, detrás de los ojos") + I_ +
        "Que conste que te avisé. §5Buena lectura.§r\n\n§e§lMisión aceptada:§r " + nombre + "\n§7" + c["res"], [("Vuelvo cuando la página esté llena.", -1, ORO)], fx="acepta", quest=q, avq=avq)
    dlg(est, "Iguin: " + c["tit"] + " (en curso)", acc("Iguin pone el oído sobre el libro") + I_ + "Aún no. §7La página sigue murmurando. Eso es que falta algo.§r\n\n§e" + nombre + "§r\n§7" + c["res"] +
        ("\n\n" + pista(c) if c["obj"] else "") + "\n\n§8El progreso se ve en tu registro de misiones. Al terminar, vuelve a hablarme.",
        ([("🖋 Necesito otra vez la página o la bolsa", COPIAS, VERDE)] if any(o["t"] in ("ritual", "sukuna") for o in (c["obj"] or [])) else []) + [("◀ Volver", HUB, GRIS)], fx="estado", avq=[(ACTIVE, q)])
    HUB_OPTS += [("✒ %s · %s" % (ROM[k], c["tit"]), ofr, ORO), ("⏳ %s · %s (en curso)" % (ROM[k], c["tit"]), est, MORADO)]
    comp = c["ok"] + "\n\n§6✦ " + "\n§6✦ ".join(nomprem(p) for p in c["prem"])
    if c["items"]:
        assert len(c["items"]) <= 3  # el inventario de la mision de CNPC solo tiene 3 huecos
        s = quest(q, nombre, 0, c["res"], comp, [], c["xp"], completer="Iguin", completion=0, items=[item(i, a, n) for i, (a, n) in enumerate(c["items"])])
        s = s.replace('"IgnoreDamage": 0b', '"IgnoreDamage": 1b')
    else:
        s = quest(q, nombre, 5, c["res"], comp, [], c["xp"], completer="Iguin", completion=0)
        s = s[:-2] + ', "QuestManual": [ %s ] }' % ", ".join('{ "Value": %d, "Slot": %s }' % (o["n"], js(o["k"])) for o in c["obj"])
        CONF[q] = c["obj"]
    Q[q] = s

# ---------------- secretos por tomo y final ----------------
SEC = [
 (10620, QID[2], "🔓 Nota al margen: la primera sombra", "Iguin: Nota al margen (Tomo I)",
  acc("Ahora que has terminado el primer tomo, en el margen del libro ha aparecido una nota con letra de niña") + I_ +
  "Ah. Esa. No hagas caso, es vieja.\n\n§7«Hoy el maestro me ha dicho que no tengo talento. Lo ha dicho con cariño. He vuelto a casa por el camino largo para que nadie me viera la cara. En la feria había una señora vendiendo cuentos.»§r\n\n"
  + acc("Pasa la mano por encima y la nota desaparece") + I_ + "Sí. A mí también me vendieron uno. §7¿De dónde creías que salen las vendedoras de libros?"),
 (10621, QID[5], "🔓 Nota al margen: la costurera", "Iguin: Nota al margen (Tomo II)",
  acc("La nota del segundo tomo está cosida al papel con hilo rojo") + I_ +
  "§7«La señora de los cuentos tenía aprendices. Éramos siete. Nos enseñó a escribir sobre la piel. Dijo que así no se borraba. A la costurera le salía mejor que a nadie; se reía mientras cosía. Una mañana no pudo parar de coser.»§r\n\n"
  "§5Se llamaba Lis.§r En el libro pone «la Doncella». Los libros son así: te quitan el nombre y te dan un título. §7Gracias por ir tú. Yo subí a esa cumbre tres veces y las tres me di la vuelta."),
 (10622, QID[9], "🔓 Nota al margen: la rueda", "Iguin: Nota al margen (Tomo III)",
  acc("La nota del tercer tomo no tiene palabras. Es un dibujo: siete niños en fila. Seis están tachados con mucho cuidado, casi con ternura") + I_ +
  "Uno copió los ojos. Otra, los cortes. Otro, las bestias. §7La maestra nos dijo que los guardianes tenían mil años. Mentía. Mentía en todo menos en lo importante.§r\n\n"
  "Los has ido liberando, uno por uno, sin saberlo. ¿Lo sabías? Yo sí. §5Por eso te presté el libro.§r Tenía que haber empezado por ahí. Pero si te lo decía, ibas a hacerlo por mí, y las cosas que se hacen por otro se hacen peor.\n\n§7Queda uno. Al que cerró el libro no lo dibujé nunca. Era mi hermano."),
 (10623, QID[12], "🔓 Nota al margen: quien cerró el libro", "Iguin: Nota al margen (Tomo IV)",
  acc("La última nota está escrita del revés. Hay que leerla en el reflejo de la ventana") + I_ +
  "§7«Si alguien lee esto: mi hermana no tiene la culpa. Ella quería enseñar. Yo cerré el libro desde dentro para que no la alcanzara a ella. Dile que ya puede quitarse la máscara.»§r\n\n"
  + acc("Iguin lee la nota tres veces. Luego dobla la hoja y se la guarda, no en el libro, sino en el pecho") + I_ +
  "Qué letra tan fea ha tenido siempre.\n\n§5Falta el último capítulo. Vamos a terminarlo. Los dos solos no podríamos: por suerte, tú conoces a gente."),
]
for did, q, opt_t, tit, txt in SEC:
    dlg(did, tit, txt, [("◀ Volver al libro", HUB, GRIS)], fx="triste", avq=[(AFTER, q)])
    HUB_OPTS.append((opt_t, did, AZUL))
FA = acc("Iguin se ha puesto la máscara. Al verte, se lo piensa. Y se la quita. Debajo hay una mujer de edad incierta, con media cara llena de letras diminutas, escritas unas sobre otras durante años. Sonríe con la otra media, como quien prueba una llave") + I_ + "Hola. Encantada. Soy Iguin.\n\n"
FINAL = {
 0: "No sé tu historia. Es la única que no he leído antes de tiempo, y no sabes qué alivio. §7Me has sorprendido catorce veces. Las tengo contadas.",
 1: "§6SirCalus.§r Te dije que habías aprendido a cerrar puertas. Me equivoqué contigo. §7Lo escribo aquí, con fecha, porque no pasa a menudo.§r Has tenido en las manos el fuego del Rey y la hoja que corta el fuego, y no has usado ninguno para que te tuvieran miedo. §lEso no se enseña. Yo lo intenté siete veces.",
 2: "§dUshio.§r Ninguno de los que te escriben poemas te ha visto como te he visto yo: con ceniza en el pelo, discutiendo con un sapo de tres metros. §lEstabas magnífica.§r El libro que no hablaba de ti ahora termina con tu letra. §7Es una letra preciosa. No se la dejes corregir a nadie.",
 3: "§dPinki.§r Te dijeron que no era para ti. A mí me lo dijeron a tu edad y me lo creí, y mira. §lTú no te lo creíste.§r Me has devuelto algo que ni siquiera sabía que me habían robado. §7Ve a decírselo a Thorne. O no. Sé feliz delante de él. Le va a molestar más.",
 4: "§bLeon.§r Viniste a este libro como quien entra en una casa con una bomba dentro. Y la has desactivado leyendo. §7Nunca volverán a pillarte sin saber lo que hay en el frasco.§r §lDuerme esta noche. Yo vigilo la estantería.",
 5: "§6Maestre Arven.§r Podrías haberme denunciado el primer día. Tenías el papel, la firma y la obligación. Y en vez de eso leíste. §lOjalá mi maestro hubiera sido usted.§r §7Lo digo de usted, por una vez.",
 6: "§5Alaric.§r Tú podías haber cerrado el libro con un parpadeo. §7Lo supe desde el principio. Y aun así bajaste a por la tinta, y trajiste los dieciséis libros, contados.§r §lNo sé qué eres. Pero sé que has pedido las cosas por favor, y eso, en los de arriba, no lo había leído nunca.",
 7: "§aJawi.§r Te dije que el papel es madera que aprendió a escuchar. §7Has escuchado hasta el final.§r §lAhora echa raíces. Y si alguna vez te quieren hacer astillas, recuerda que las mejores historias se escriben en eso.",
 8: "§bValha.§r Te dije que no preguntaría qué página te arrancaron. No voy a hacerlo. §lSolo quería que vieras que el libro sigue teniendo final.§r §7Y que no era el que te contaron.",
 9: "§6Buzarro.§r Tocaste todo lo que te dije que no tocaras. ¡Todo! §7Y si no lo hubieras hecho, seguiríamos en el capítulo tercero.§r §lEres un desastre y mi lector favorito. No se lo digas a los demás, que se lo digo a todos.",
}
FB = ("\n\n" + acc("Coloca «Horno: Abierto» en la estantería, entre un tratado de apicultura y un libro de cuentos. Ya no está caliente") + I_ +
      "Me he pasado la vida diciendo que la magia tenía que ser de todos. Y me daba igual a quién se la pusiera en las manos, con tal de demostrar que tenía razón. §7Esa parte no la digo cuando vendo.§r\n\n"
      "Tú has hecho algo que no venía en ningún margen: §lsaberlo todo y seguir siendo tú§r. Pues era eso. Era tan sencillo que ni el Cónclave, ni la Torre, ni el Rey, ni yo lo habíamos probado.\n\n"
      "Mañana bajaré a la ciudad con la maleta. Seguiré vendiendo cuentos. §lPero voy a quedarme sentada al lado mientras los leen.§r\n\n"
      "§5Gracias por devolverme el libro. Eres la primera persona que lo hace.")
for i in range(10):
    dlg(10650 + i, "Iguin: Sin máscara", FA + FINAL[i] + FB, [("📕 Adiós, Iguin.", -1, ORO)] + BACK, fx="final", avq=[(AFTER, QID[-1])], score=i)
    HUB_OPTS.append(("🏆 Lo que Iguin quería decirte", 10650 + i, ORO))

dlg(HUB, "«Horno: Abierto»",
    acc("Iguin coloca el libro frente a ti y lo gira para que puedas leerlo. Pesa más de lo que debería") + I_ +
    "Catorce capítulos en cuatro tomos. §7Se leen en orden y una sola vez.§r Al final sabrás todo lo que supo el Rey de las Maldiciones, y tendrás todo lo que tuvo.\n\n"
    "§8Tomo I · Tinta§7 — aprender a leer.\n§8Tomo II · Filo§7 — aprender a cortar.\n§8Tomo III · Sombra§7 — aprender a no estar solo.\n§8Tomo IV · Carne§7 — aprender a parar.§r\n\n"
    "§5Los enemigos difíciles cuentan para todos los lectores que estén cerca. Leer en compañía no es trampa.",
    HUB_OPTS + BACK + FINQ, fx="hub")

# ---------------- copias ----------------
GRUPOS = [(10631 + j, QID[k], k) for j, k in enumerate([k for k, c in enumerate(C) if any(not isinstance(p, str) and p[0] == "s" for p in c["prem"])])]
COP = {}
dlg(COPIAS, "Iguin: Copias y recambios",
    acc("Suspira, abre un cajón y saca una pila de copias con tu nombre") + I_ +
    "Lo sabía. §7Siempre hago copias. La gente pierde hasta los ojos.§r\n\n"
    "Los §lpergaminos§r de un capítulo que ya hayas terminado te los vuelvo a escribir, §eun capítulo cada 24 horas§r: me duele la muñeca. Las §lPáginas Selladas§r y la §lBolsa§r, siempre que la misión siga en curso y no la lleves encima.\n\n"
    "§8Escribe los pergaminos en tu grimorio con una mesa de inscripción. Leídos del rollo, se consumen.",
    [("📜 Dame otra vez la Página Sellada", 10624 + i, VERDE) for i in range(4)] + [("🎒 Dame otra Bolsa de los Veinte Dedos", 10628, VERDE)] +
    [("📜 Copias del capítulo %s: %s" % (ROM[k], C[k]["tit"]), did, VERDE) for did, q, k in GRUPOS] + BACK, fx="lore")
RIT = [(QID[k], o["g"]) for k, c in enumerate(C) for o in (c["obj"] or []) if o["t"] == "ritual"]
for i, (q, g) in enumerate(RIT):
    dlg(10624 + i, "Iguin: Otra página", acc("Arranca una hoja idéntica a la anterior. Esta vez la dobla ella") + I_ + "Con cuidado. §7Muerde por la esquina izquierda.", [("Gracias.", -1, GRIS)], fx="estado", avq=[(ACTIVE, q)])
    COP[10624 + i] = {"pag": g, "q": q}
dlg(10628, "Iguin: Otra bolsa", acc("Mete la mano en una caja, cuenta hasta veinte y anuda la bolsa") + I_ + "¿Te ha ganado? No pongas esa cara. A mí me gana y está encerrado en un libro.\n\n§7Si acabas de usarla, espera unos minutos: la tinta tiene que secarse.",
    [("Esta vez llevaré compañía.", -1, GRIS)], fx="estado", avq=[(ACTIVE, QID[-1])])
COP[10628] = {"bolsa": 1, "q": QID[-1]}
for did, q, k in GRUPOS:
    dlg(did, "Iguin: Copias de «%s»" % C[k]["tit"], acc("Escribe sin mirar, a una velocidad que da un poco de miedo") + I_ + "Si los he copiado hoy, los tendrás. Si ya me hiciste escribir en las últimas veinticuatro horas, §7verás que la mesa está vacía y yo, muy digna§r.",
        [("Gracias, Iguin.", -1, GRIS), ("◀ Volver", COPIAS, GRIS)], fx="estado", avq=[(AFTER, q)])
    COP[did] = {"copia": k + 1, "q": q}

# ================= EFECTOS (los lanza el script del NPC) =================
def snd(s, v=0.7, p=1.0): return "playsound %s master @s ~ ~ ~ %s %s" % (s, v, p)
def mus(t): return ["stopsound @s record", "playsound sexyland:%s record @s ~ ~ ~ 0.8 1" % t]
def part(p, dy, d, sp, n): return "particle %s ~ ~%s ~ %s %s %s %s %d normal @a" % (p, dy, d, round(d * 0.7, 2), d, sp, n)
F["raiz"] = mus("mision.misterio") + [snd("minecraft:item.book.page_turn", 0.9, 0.7), snd("minecraft:block.enchantment_table.use", 0.5, 0.6), part("minecraft:enchant", 1.6, 1.4, 0.6, 90), part("minecraft:witch", 1.2, 0.9, 0.02, 14)]
F["lore"] = [snd("minecraft:item.book.page_turn", 0.9, 0.9), part("minecraft:enchant", 1.4, 1.0, 0.4, 45)]
F["intimo"] = mus("valyria.claro_de_luna") + [snd("minecraft:block.amethyst_block.chime", 0.6, 0.6), part("minecraft:end_rod", 1.6, 1.0, 0.01, 16)]
F["triste"] = mus("mision.lamento") + [snd("minecraft:item.book.page_turn", 0.7, 0.5), part("minecraft:falling_obsidian_tear", 2.2, 1.0, 0, 18)]
F["ojo"] = mus("valyria.eco_de_la_cripta") + [snd("minecraft:entity.warden.heartbeat", 0.8, 0.8), part("minecraft:portal", 1.4, 1.0, 0.4, 60)]
F["rey"] = mus("valyria.dies_irae") + [snd("minecraft:entity.wither.ambient", 0.3, 0.5), part("minecraft:crimson_spore", 1.4, 1.6, 0.02, 90), part("minecraft:soul", 0.6, 1.2, 0.03, 14)]
F["horno"] = mus("valyria.aliento_del_dragon") + [snd("minecraft:block.blastfurnace.fire_crackle", 1.0, 0.7), snd("minecraft:item.firecharge.use", 0.5, 0.6), part("minecraft:flame", 1.0, 1.2, 0.03, 60), part("minecraft:lava", 1.0, 0.8, 0, 8)]
F["sombras"] = mus("mision.misterio") + [snd("minecraft:entity.wolf.growl", 0.6, 0.6), part("minecraft:squid_ink", 1.0, 1.4, 0.03, 60)]
F["hub"] = mus("mision.secreto_descubierto") + [snd("minecraft:block.enchantment_table.use", 0.7, 0.7), part("minecraft:enchant", 1.6, 1.2, 0.5, 70), part("minecraft:flame", 0.9, 0.7, 0.01, 12)]
F["oferta"] = [snd("minecraft:item.book.page_turn", 1.0, 0.6), snd("minecraft:block.respawn_anchor.ambient", 0.4, 0.8), part("minecraft:squid_ink", 1.2, 0.6, 0.02, 14)]
F["acepta"] = mus("mision.mision_aceptada") + [snd("minecraft:ui.cartography_table.take_result", 1.0, 0.7), part("minecraft:enchant", 1.4, 1.0, 0.8, 90), part("minecraft:witch", 1.2, 0.8, 0.05, 20),
    'title @s actionbar {"text":"Tu nombre se seca en el margen...","color":"dark_purple","italic":true}']
F["estado"] = [snd("minecraft:item.book.page_turn", 0.7, 1.1), part("minecraft:enchant", 1.4, 0.8, 0.3, 25)]
F["final"] = mus("valyria.claro_de_luna") + ['title @s times 20 100 40', 'title @s subtitle {"text":"El libro está cerrado.","color":"gray","italic":true}', 'title @s title {"text":"Sin máscara","color":"dark_purple","bold":true}',
    snd("minecraft:block.amethyst_block.resonate", 1.0, 0.7), part("minecraft:end_rod", 1.6, 1.6, 0.02, 60), part("minecraft:cherry_leaves", 3.0, 2.0, 0.01, 60)]

def lore(*ls): return "Lore:[%s]" % ",".join("'%s'" % jtxt(l, c, italic=True) for l, c in ls)
def scroll(sp, lv):
    return ('give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"furnace_open:%s",index:0,level:%d}]},sl_mision:1b,display:{%s}} 1') % (
        sp, lv, lore((NOM[sp] + " · «Horno: Abierto»", "dark_red"), ("Copiado por Iguin", "dark_purple")))
def obj_(iid, n=1):
    nm, l = OBJN[iid]
    return "give @s furnace_open:%s{sl_mision:1b,display:{Name:'%s',%s}} %d" % (iid, jtxt(nm, "dark_red", True), lore((l, "gray"), ("De la colección de Iguin", "dark_purple")), n)
def dar(p): return obj_(p) if isinstance(p, str) else (scroll(p[1], p[2]) if p[0] == "s" else obj_(p[1], p[2]))
GN = {"escriba": "El Escriba sin Ojos", "doncella": "La Doncella de los Mil Cortes", "bestia": "La Bestia de la Rueda Rota", "carcelero": "El Carcelero de la Carne"}
GD = {"escriba": "De noche, a cielo abierto, lejos de Valdoria.", "doncella": "A cielo abierto, a altura 110 o más.", "bestia": "De noche, a cielo abierto, a mil bloques de Valdoria.", "carcelero": "En el Nether, en una sala amplia."}
for g in GN:
    F["pagina_" + g] = ["give @s minecraft:paper{sl_iguin_pag:\"%s\",sl_mision:1b,Enchantments:[{id:\"minecraft:unbreaking\",lvl:1s}],HideFlags:1,display:{Name:'%s',%s}} 1" % (
        g, jtxt("Página Sellada: " + GN[g], "dark_purple", True), lore(("Clic derecho para romper el sello.", "gray"), (GD[g], "gold"), ("No se gasta: puedes volver a intentarlo.", "dark_gray")))]
F["bolsa"] = [obj_("finger_pouch")]
for k, c in enumerate(C):
    L = []
    if k == 0: L.append("power grant @s sexyland:furnace_conjuros")
    L += [dar(p) for p in c["prem"]]
    fin_tomo = k in (2, 5, 9, 13)
    L += mus("mision.mision_completada" if not fin_tomo else "arena.victoria") + ['title @s times 10 70 20', 'title @s subtitle {"text":"%s","color":"gold"}' % c["tit"],
        'title @s title {"text":"✒ Capítulo %s ✒","color":"dark_purple","bold":true}' % ROM[k] if not fin_tomo else 'title @s title {"text":"%s","color":"dark_red","bold":true}' % (c["tomo"].split(" · ")[0] + " completado"),
        snd("minecraft:item.book.page_turn", 1.0, 0.5), snd("minecraft:block.respawn_anchor.set_spawn", 0.5, 0.7), part("minecraft:enchant", 1.6, 1.4, 1.0, 140), part("minecraft:crimson_spore", 1.2, 1.4, 0.05, 60), part("minecraft:flame", 0.6, 1.0, 0.03, 30)]
    if k == 13:
        L += ["tag @s add sl_lector_horno", 'tellraw @a ["",{"text":"📕 ","color":"dark_red"},{"selector":"@s","color":"gold","bold":true},{"text":" ha leído los catorce capítulos de ","color":"gray"},{"text":"«Horno: Abierto»","color":"dark_red","bold":true},{"text":" y ha derrotado al Rey de las Maldiciones.","color":"gray"}]']
    F["premio_%d" % (k + 1)] = L
    ss = [p for p in c["prem"] if not isinstance(p, str) and p[0] == "s"]
    if ss: F["copia_%d" % (k + 1)] = [scroll(p[1], p[2]) for p in ss]
F["cargar"] = ["scoreboard objectives add sl_yami dummy"]

LINES = ["§7*pasa una página sin tocarla*", "¿Buscas un cuento? §5Tengo uno que también te busca a ti.", "Chist. §7Los de la derecha están durmiendo.", "Dicen que la magia no es para todos. §5Qué cómodo para ellos.",
         "§7*el ojo de la máscara te sigue; ella no ha girado la cabeza*", "Si el libro está caliente, no lo abras. §7Bueno. Ábrelo un poco.", "El Canciller me ha pedido silencio. §5Si él supiera.", "A tres monedas el cuento. §7A los curiosos, gratis.",
         "Toda puerta cerrada es un cuento a medias.", "§7*atrapa una mariposa de luz entre dos páginas*", "No soy mala. §5Soy una lectora impaciente.", "¿Oyes masticar? §7Yo tampoco.",
         "Los márgenes dicen la verdad. §5Lee siempre los márgenes.", "§7*endereza un libro; tres estantes suspiran*", "Yo no vendo respuestas. §5Vendo mejores preguntas.", "Cuidado con la sombra. La estás pisando."]

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in Q.items(): open(f"{O}/quests/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in F.items(): open(f"{O}/functions/{k}.mcfunction", "w", encoding="utf-8").write("\n".join(v) + "\n")
SPELLS = ["jie", "ba", "grid_slash", "slash_infinity", "zero_jie", "world_slash", "malevolent_shrine", "hollow_wicker_basket", "zao_kai", "ten_shadows"] + [s for s in NOM if s.startswith("shadow_")]
power = {"hidden": True, "type": "otherworldorigins:allowed_spells", "entries": ["@furnace_open:sukuna"] + ["furnace_open:" + s for s in SPELLS]}
json.dump(power, open(O + "/furnace_conjuros.json", "w"), indent=1)


# ---------------- acertijos susurrados ----------------
AC = {
 "Last_Chances": ("Chist, SirCalus. No desenvaines: solo soy una voz entre dos páginas.",
   ["Mi casa fue nido antes que torre,", "y su piedra aún respira aunque nadie la despierte.", "La rodea el agua, que no puede apagarla.", "Los que duermen arriba me buscan por todo el reino", "y cada mañana me dan los buenos días."],
   "Tú que cortas la magia: ¿sabes dónde se amontona tanta que ya nadie repara en una bruja más?"),
 "Ushio84": ("Ushio, querida. Esto no es un poema, así que puedes respirar.",
   ["Vivo entre mil voces y reina el silencio.", "Tengo hojas y no soy bosque; tengo lomos y no soy rebaño.", "Por mi ventana solo se ve mar.", "Bajo mis pies hubo alas más grandes que tu casa,", "y sobre mi cabeza hombres que cobran por dejar soñar."],
   "Una elfa sabe leer un bosque. Veamos si encuentra el único cuyas hojas no caen en otoño."),
 "Pinki_28": ("¡Pinki! Baja la voz. Bueno, no has dicho nada. Bájala igual.",
   ["Te piden un papel para entrar en mi casa,", "y mi casa está hecha de papel.", "Sal de la Catedral y camina hacia donde nunca da el sol,", "hasta que se te acabe la tierra y te sobre el agua.", "¿Ves la roca negra? Ahora cuenta escaleras, no permisos."],
   "Ellos guardan la puerta. Yo guardo los libros. Adivina quién manda."),
 "RZ_Vergil3": ("Agente Kennedy. Informe confidencial. Queme esto después de leerlo. O no, me da pena el papel.",
   ["Sospechosa: sombrero ancho, un solo ojo, ninguna cara.", "Última posición: una isla con una sola torre y demasiados magos.", "Coartada: ordena los estantes.", "Testigos: todos. La saludan a diario.", "Punto débil: no sabe irse sin terminar el capítulo."],
   "El lugar más seguro para una fugitiva es la comisaría, Leon. ¿Cuál es la comisaría de los magos?"),
 "Roda33": ("Gran Maestre. Disculpe la intromisión; no he encontrado el impreso correspondiente.",
   ["Usted firma permisos para la espada.", "Otros, al norte, los firman para el milagro.", "Entre su mesa y la de ellos hay un mar y mucho orgullo.", "Yo estoy sentada en la de ellos, dos pisos por debajo del orgullo,", "donde se guarda todo lo que archivan para no leerlo."],
   "Venga con curiosidad o venga con grilletes. Pero límpiese las botas: hay alfombra."),
 "SenpaiAlchemist": ("Mi señor Alaric. Sé que ya lo sabe. Hágame el favor de fingir.",
   ["Donde el dragón enfrió su sangre y la llamaron cimiento,", "donde se mide el cielo por no atreverse a mirarlo,", "hay una sala en la que todos callan", "y un solo libro que mastica.", "Yo soy la que le tapa la boca."],
   "Los dioses de los cuentos siempre lo saben todo. Y siempre, siempre, bajan a comprobarlo."),
 "JawiKunFF": ("Jawi Roble. Un pajarito de papel me ha dicho que tienes la cabeza dura. Es un cumplido.",
   ["Tus parientes cayeron en el bosque,", "los hicieron finos, los hicieron blancos,", "y los trajeron en barco a una roca donde no crece un árbol.", "Aquí están todos, de pie, muy apretados,", "contando historias a quien los abre."],
   "Ven a verlos. Pregunta por los magos de la isla negra y luego no preguntes por mí."),
 "erVeneCEO": ("Valha. No te asustes. Ya sé que no te asustas.",
   ["Hay un sitio donde nada se pierde del todo,", "porque alguien lo apuntó antes de que se fuera.", "Lo guarda el mar por los cuatro costados", "y lo calienta un fuego que nadie ha encendido.", "Busca la torre que se ve desde lejos y la sala que no visita nadie."],
   "Si llevas mucho tiempo buscando una página, empieza por donde viven las páginas."),
 "Maltasar3": ("Buzarro. NO toques esta nota. …La has tocado. Perfecto, eres tú.",
   ["Hay una isla que dice «no pasar».", "Tiene una torre que dice «no subir».", "Tiene una sala que dice «no hablar».", "Tiene un libro que dice «no abrir».", "Yo estoy al lado del libro, guardándote el sitio."],
   "Pista para impacientes: moja los pies hacia el norte y sigue el olor a dragón chamuscado."),
 "nanogallego": ("Kael Draven. Qué nombre tan de portada. Dame un momento, que lo apunto.",
   ["Soy vendedora y no tengo tienda.", "Soy prófuga y no me escondo.", "Mi escaparate tiene quinientos lomos y ninguna silla libre,", "y el dueño del local, que mide las estrellas,", "me mandó callar sin preguntarme el nombre."],
   "Al norte de los rezos, en mitad del agua, sobre piedra de dragón. Ya casi te lo he dicho. Qué vergüenza."),
}

AC2 = {
 "Last_Chances": ("SirCalus, ¿sigues dando vueltas? Tienes la luz muy larga y la vista muy corta. Te acerco el candil.",
   ["Ponte de espaldas a la Catedral y mira al norte.", "Donde se acaba la tierra empieza el agua,", "y donde el agua se cansa hay una torre negra.", "Allí vive el que reparte licencias.", "Yo estoy donde él guarda lo que no quiere que leas."],
   "Thorne arriba, los libros en medio y yo entre los libros. No hagas ruido al entrar: se despiertan."),
 "Ushio84": ("Ushio, querida, el primero era para presumir. Este es para que llegues.",
   ["Mi bosque de papel crece dentro de una torre,", "la torre crece sobre una roca,", "la roca crece en mitad del mar,", "y el mar empieza al norte de Valdoria.", "Su nombre suena a dragón: empieza por Val y no termina en doria."],
   "Pregunta por la biblioteca. Soy la única que no levanta la vista cuando entras. Es mentira: la levanto."),
 "Pinki_28": ("¡Pinki! Vale, vale, te hago un mapa. Sin dibujos, que luego me acusan de cosas.",
   ["Uno: sal de Valdoria por el norte, pasada la Catedral.", "Dos: cruza el agua.", "Tres: sube a la torre de los magos, la de la roca negra.", "Cuatro: busca la sala con más libros que personas.", "Cinco: la del sombrero grande soy yo."],
   "Si alguien te pide la licencia, dile que vienes a leer. Nunca saben qué contestar a eso."),
 "RZ_Vergil3": ("Agente Kennedy. Ampliación del informe. Se nota que quiere que la encuentren.",
   ["Lugar: Torre de los magos, isla al norte de la Catedral.", "Acceso: por mar. O por aire, si le sobra estilo.", "Planta: la de la biblioteca.", "Referencia: el Arcano Cassian trabaja a pocos pasos.", "Descripción: sombrero, máscara, un ojo. No dispare al ojo."],
   "Traiga la mano lejos de la funda y le prestaré un libro. Es más de lo que ofrecen casi todos."),
 "Roda33": ("Gran Maestre, le adjunto las indicaciones por triplicado. Las otras dos copias me las he comido.",
   ["Parta de su Gremio y deje la Catedral a la espalda.", "Siga al norte hasta que el camino pida barca.", "Verá la Torre donde La Alta Concordia sella y resella.", "No suba al despacho del Canciller: quédese en la biblioteca.", "Mostrador no hay. Vendedora, sí."],
   "Dígales que viene a consultar un reglamento. Le dejarán solo de inmediato."),
 "SenpaiAlchemist": ("Mi señor Alaric. Segundo acertijo. Ya que finge, finjamos los dos.",
   ["Al norte de los que le rezan,", "cruzando un mar que le conoce,", "en la torre de Valyria, que mide su cielo,", "hay una biblioteca", "y en ella una bruja que hoy ha barrido por si venía."],
   "No es un acertijo, lo sé. A usted me daba apuro ponérselo difícil."),
 "JawiKunFF": ("Jawi, he consultado con tus parientes de papel. Dicen que te lo diga más claro.",
   ["De Valdoria, al norte.", "Del norte, al mar.", "Del mar, a la isla de piedra negra.", "De la isla, a la torre de los magos.", "De la torre, a la sala de los libros. De los libros, a mí."],
   "Seis pasos. Un roble tarda más, pero un roble no tiene barca."),
 "erVeneCEO": ("Valha, no me gusta hacer esperar a quien ya ha esperado bastante.",
   ["Camina hasta la Catedral y no entres.", "Sigue al norte, hasta oír las olas.", "La torre que se ve sola en el agua es la de Valyria.", "Dentro hay una biblioteca con las luces encendidas.", "Las he dejado encendidas yo."],
   "Ven cuando quieras. Una página en blanco no caduca."),
 "Maltasar3": ("Buzarro. Lo estás buscando en una taberna, ¿a que sí? No estoy en una taberna.",
   ["Mira al norte. El otro norte.", "¿Ves agua? Crúzala. No te la bebas.", "¿Ves una torre negra llena de magos serios? Entra.", "¿Ves libros? Muchos. No los lamas.", "¿Ves un sombrero enorme? Hola."],
   "Se llama Torre de Valyria. Ya está, ya lo he dicho. Contigo no hay suspense posible."),
 "nanogallego": ("Kael Draven, un buen protagonista siempre recibe una segunda pista.",
   ["El dueño del local es el Gran Canciller Thorne.", "El local es una torre en una isla.", "La isla queda al norte de Valdoria, tras la Catedral.", "La sala es la única en la que nadie habla.", "La vendedora es la que sonríe sin cara."],
   "Ahora ya solo te falta el capítulo en el que apareces tú."),
}
SUS = {}
for nm, (a, vs, z) in list(AC.items()) + [(n + '#2', v) for n, v in AC2.items()]:
    SUS[nm] = ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": True},
               {"text": "«" + a + "\n\n", "color": "light_purple", "italic": True}] + [{"text": "   " + v + "\n", "color": "gold", "italic": True} for v in vs] + [
               {"text": "\n" + z, "color": "light_purple", "italic": True}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": True}]

# ---------------- scripts ----------------
PAG = {QID[k]: o["g"] for k, c in enumerate(C) for o in (c["obj"] or []) if o["t"] == "ritual"}
src = open(O + "/plantilla_jugador.js", encoding="utf-8").read()
src = src.replace("/*__CONF__*/", json.dumps(CONF, ensure_ascii=False)).replace("/*__PAG__*/", json.dumps(PAG)).replace("/*__SPELLS__*/", json.dumps(SPELLS)).replace("/*__SUS__*/{}", json.dumps(SUS, ensure_ascii=False) if os.environ.get("SUSURROS") else "{}")
open(O + "/sexyland_iguin_jugador.js", "w", encoding="utf-8").write(src)
npcs = open(O + "/plantilla_npc.js", encoding="utf-8").read()
npcs = npcs.replace("/*__FX__*/", json.dumps(FX)).replace("/*__COP__*/", json.dumps(COP))
open(O + "/sexyland_iguin.js", "w", encoding="utf-8").write(npcs)

def q_(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
opts = ['{DialogSlot:%d,NPCDialog:{OptionType:1,Title:"Iguin",Dialog:%d,DialogCommand:"",DialogColor:9109644}}' % (sl, r) for sl, r in enumerate(ROOTS[1:] + [ROOT0, ROOT_FALLBACK])]
cmds = ['data merge entity %s {NPCDialogOptions:[%s]}' % (UUID, ",".join(opts)),
        'data merge entity %s {NpcLines:{Lines:[%s]}}' % (UUID, ",".join('{Song:"",Slot:%d,Line:%s}' % (i, q_(l)) for i, l in enumerate(LINES))),
        'data merge entity %s {ScriptEnabled:1b,Scripts:[{Console:[],ScriptList:[{Line:"sexyland_iguin.js"}],Script:""}]}' % UUID]
bundle = {}
for k in D: bundle["world/customnpcs/dialogs/SexyLand/%d.json" % k] = open(f"{O}/dialogs/{k}.json", encoding="utf-8").read()
for k in Q: bundle["world/customnpcs/quests/SexyLand/%d.json" % k] = open(f"{O}/quests/{k}.json", encoding="utf-8").read()
for k in F: bundle["world/datapacks/sexyland_libros/data/sexyland/functions/iguin/%s.mcfunction" % k] = open(f"{O}/functions/{k}.mcfunction", encoding="utf-8").read()
bundle["world/datapacks/sexyland_libros/data/sexyland/powers/furnace_conjuros.json"] = open(O + "/furnace_conjuros.json").read()
for s in ("sexyland_iguin_jugador.js", "sexyland_iguin.js"): bundle["world/customnpcs/scripts/ecmascript/" + s] = open(O + "/" + s, encoding="utf-8").read()
json.dump(bundle, open(O + "/bundle.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump(cmds, open(O + "/cmds.json", "w", encoding="utf-8"), ensure_ascii=False)
# enlaces
import re
for k, v in D.items():
    for m in re.findall(r'"Dialog": (\d+)', v): assert int(m) in D, (k, m)
print("ok dialogs", len(D), "quests", len(Q), "functions", len(F), "cmds", [len(c) for c in cmds], "chars", sum(map(len, D.values())))
used = [p for c in C for p in c["prem"]]
print("items sin dar:", set(OBJN) - {p if isinstance(p, str) else p[1] for p in used}, "hechizos sin dar:", set(NOM) - {p[1] for p in used if not isinstance(p, str) and p[0] == "s"})
