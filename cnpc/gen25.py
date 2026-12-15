# -*- coding: utf-8 -*-
# Aventureros del Gremio (III): 7 protagonistas adaptados al lore de Eldoria (dialogos 10160-10201)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros3"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []
BASE = 10160

def npc(i, uuid, slug, nombre, sonido, intro, temas, despedida, encargo, lineas):
    b = BASE + i * 6
    R, E = b, b + 4
    ops = [(t[0], b + 1 + k, t[1]) for k, t in enumerate(temas)]
    ops.append(("📜 ¿Tienes algún encargo para mí?", E, VERDE))
    ops.append((despedida, -1, GRIS))
    D[R] = dialog(R, nombre + " · Aventurero", intro, ops, sound=sonido)
    for k, t in enumerate(temas):
        did = b + 1 + k
        otros = [(o[0], b + 1 + j, o[1]) for j, o in enumerate(temas) if j != k]
        D[did] = dialog(did, nombre + ": " + t[2], t[3], otros + [("Volver", R, GRIS)])
    D[E] = dialog(E, nombre + ": Encargos", encargo, [("Volver", R, GRIS)])
    APPLY.append({"uuid": uuid, "slug": slug, "name": nombre, "dialog": R, "lines": lineas})

def P_(color, n): return "§%s§l%s:§r " % (color, n)
def acc(t): return "§7§o(" + t + ")§r\n\n"

# 0 ---------------- MELIODAS ----------------
ME = P_("6", "Meliodas")
npc(0, "5a3d4bd6-4e3a-4833-944b-b1e9e9f3d30c", "meliodas", "Meliodas", "minecraft:entity.player.burp",
    acc("Un muchacho rubio, bajito, con una espada rota al cinto, te sirve una jarra de cerveza que no has pedido y sonríe como si os conocierais de toda la vida") + ME +
    "¡Bienvenido! Siéntate, siéntate. La primera ronda la pago yo... bueno, la pagas tú, pero yo te la sirvo con mucho cariño.\n\n§7¿Qué te trae por aquí?",
    [("🍺 ¿Eres tabernero o aventurero?", ORO, "La taberna",
      acc("Se rasca la nuca, orgulloso") + ME +
      "¡Las dos cosas! Tengo un sueño: una taberna que se mueva por los caminos de Eldoria. Donde llegue, cerveza fría y un sitio seguro para dormir.\n\n"
      "El Gremio me deja servir aquí mientras tanto. §6Edergart dice que mi cerveza sabe a agua de charco§r.\n\n"
      "§7...Tiene razón. Pero la sirvo con estilo."),
     ("⚔ ¿Por qué llevas una espada rota?", ROJO, "La espada rota",
      acc("Por un instante, la sonrisa se le queda quieta en la cara") + ME +
      "Era de una orden de caballeros. Siete. Nos acusaron de algo que no hicimos y nos separaron por todo el reino.\n\n"
      "Desde entonces busco a los otros seis. A uno ya lo tengo, ese imbécil de §7Ban§r que siempre me roba la cerveza.\n\n"
      "§7La espada está rota porque así no corto nada sin querer. Créeme: es mejor para todos."),
     ("🔥 Dicen que eres más fuerte de lo que pareces", MORADO, "Lo que esconde",
      acc("Se ríe, pero no te mira a los ojos") + ME +
      "¿Yo? Si mido lo que una escoba. Lo único que sé hacer bien es §fdevolver los golpes§r: cuanto más fuerte me pegas, más fuerte te vuelve.\n\n"
      "Y si alguna vez ves que se me ponen los ojos negros y me sale una marca en la frente... §5apártate, ¿vale?§r\n\n"
      "§7Nada, nada. Bromas de tabernero. ¿Otra ronda?")],
    "¡Que vaya bien, capitán!",
    acc("Se sube a la barra de un salto") + ME +
    "¿Trabajo? Ahora mismo estoy buscando a mis compañeros perdidos. Cuando tenga una pista, te llamo, y nos vamos de aventura. §7Tú pones las piernas, yo pongo la cerveza.",
    ["§6¡La primera ronda corre de mi cuenta! ...o de la tuya.", "*limpia una jarra con mucho estilo*", "§7¿Habéis visto a seis caballeros raros por ahí?", "¡Ban, devuélveme esa cerveza!"])

# 1 ---------------- BAN ----------------
BA = P_("c", "Ban")
npc(1, "60e37782-b338-4585-8524-b512d83e6d66", "ban", "Ban", "minecraft:entity.fox.sniff",
    acc("Un hombre alto, de pelo blanco y sonrisa de zorro, está tumbado sobre una mesa con una jarra en la mano. Ni se molesta en incorporarse") + BA +
    "Vaya, vaya. Tienes cara de llevar algo de valor encima. Tranquilo, hoy no robo. §7...Mucho.§r\n\n§7¿Qué quieres?",
    [("💰 ¿Eres un ladrón?", ORO, "El zorro",
      acc("Hace girar una moneda entre los dedos. Es tuya. No sabes cuándo te la ha quitado") + BA +
      "El mejor de Eldoria. He robado coronas, reliquias, cerveza de Meliodas... §fSobre todo cerveza de Meliodas§r.\n\n"
      "Edergart me tiene en el Gremio porque prefiere tenerme dentro, robándole a los bandidos, que fuera robándole a él.\n\n"
      "§7Toma, tu moneda. Considéralo un regalo de bienvenida."),
     ("♾ Dicen que no puedes morir", MORADO, "El inmortal",
      acc("Se encoge de hombros, como si le preguntaras por el tiempo") + BA +
      "Bebí de una fuente que no debía, en un bosque que ya no existe. Desde entonces me pueden apuñalar, quemar, colgar... y me levanto con hambre.\n\n"
      "§5No es una bendición, chaval.§r Es ver cómo envejecen los demás mientras tú sigues igual.\n\n"
      "§7He oído que hay otro en Eldoria con una maldición parecida. Si lo ves, dile que yo invito. Los que no envejecemos tenemos mucho de qué hablar."),
     ("🌳 ¿Qué había en ese bosque?", VERDE, "Elaine",
      acc("Deja la jarra. Por primera vez, no sonríe") + BA +
      "Una chica. Guardiana de la fuente. Me dio a beber para salvarme la vida... y lo pagó ella.\n\n"
      "El bosque ardió. Ella con él. §fY yo no puedo morir para ir a buscarla.§r\n\n"
      "§7Por eso robo, ¿sabes? Busco algo que devuelva lo que se llevó el fuego. Todavía no lo he encontrado. Pero tengo todo el tiempo del mundo.")],
    "Ni se te ocurra tocarme la bolsa.",
    acc("Te mira de arriba abajo, calculando cuánto vales") + BA +
    "¿Un encargo? Si es para robarle a alguien que se lo merezca, cuenta conmigo. Si es para pelear, también. §7Si es para limpiar letrinas, busca a otro.",
    ["§c¡Eh, eso estaba sin vigilar! Ya no.", "*bebe una jarra que no es suya*", "§7Una más y me voy. Mentira.", "¡Capitán, la cerveza está aguada otra vez!"])

# 2 ---------------- NATSU ----------------
NA = P_("c", "Natsu")
npc(2, "dec1927f-8a74-483d-a3d7-01592b4b0f61", "natsu_dragneel", "Natsu", "minecraft:item.firecharge.use",
    acc("Un chico de pelo rosa y bufanda de escamas blancas se está comiendo, literalmente, la llama de una antorcha. Te ve y sonríe con la boca todavía echando humo") + NA +
    "¡Eh! ¿Vienes a pelear? ¡Estoy que ardo! ¡Literalmente!\n\n§7¿Qué pasa?",
    [("🔥 ¿Te estás comiendo el fuego?", ROJO, "El fuego",
      acc("Se limpia la boca con la manga, todavía con chispas") + NA +
      "¡Claro! Me lo enseñó mi padre. Soy un §cmatadragones de fuego§r: el fuego me da fuerza, y cuanto más como, más fuerte pego.\n\n"
      "Lo único que no soporto son los barcos. Y los carros. Y los caballos. §7...Bueno, cualquier cosa que se mueva y no sea yo. Me mareo.§r"),
     ("🐉 ¿Tu padre?", ORO, "Igneel",
      acc("Se le iluminan los ojos") + NA +
      "¡Un dragón! Rojo, enorme, el más fuerte de todos. Me crió desde pequeño... y un día desapareció.\n\n"
      "Dicen que en Eldoria hay dragones en las montañas del norte. §6Cada vez que oigo que han visto uno, voy corriendo.§r Todavía no era él.\n\n"
      "§7Pero lo encontraré. Aunque tenga que preguntarle a cada dragón de este reino, uno por uno."),
     ("🤝 ¿Qué es el Gremio para ti?", VERDE, "La familia",
      acc("Se pone serio de golpe, cruzando los brazos") + NA +
      "§aMi familia.§r Punto. Aquí nadie te pregunta de dónde vienes. Te dan un sitio en la mesa y gente que te cubre la espalda.\n\n"
      "Si alguien le hace daño a uno de los nuestros... §cle quemo hasta las cejas§r.\n\n"
      "§7Edergart dice que el Gremio es «neutral». Yo digo que es nuestro.")],
    "¡No te quemes, Natsu!",
    acc("Se le encienden los puños solos") + NA +
    "¿¡Un encargo!? ¡Sí! ¡Que sea contra algo grande! ¡Un dragón! ¡Un ejército! ¡Lo que sea!\n\n"
    "§7...Pero que no haya que ir en barco. Por favor.",
    ["§c¡Estoy que ardo!", "*se come la llama de una antorcha*", "§7Ugh... no me habléis de carros...", "¡Igneel, ¿dónde te has metido?!"])

# 3 ---------------- EDWARD ELRIC ----------------
EW = P_("e", "Edward")
npc(3, "bf2324b3-458a-442d-bb5d-461c07f64ae9", "edward_elric", "Edward Elric", "minecraft:block.anvil.place",
    acc("Un muchacho rubio de trenza y abrigo rojo dibuja un círculo con tiza en el suelo. Su brazo derecho, al moverse, suena a metal") + EW +
    "Si vas a decir algo sobre mi estatura, piénsalo dos veces. §e¡NO SOY BAJITO!§r\n\n§7...Perdón. ¿Qué querías?",
    [("⚗ ¿Qué es ese círculo?", AZUL, "La alquimia",
      acc("Junta las manos y las apoya en el suelo. El círculo brilla y la piedra se levanta en forma de lanza") + EW +
      "§bAlquimia.§r Comprender, descomponer, reconstruir. Nada se crea de la nada: para obtener algo, hay que dar algo del mismo valor.\n\n"
      "Los de la Torre lo llaman «éter mal medido». Los de la Catedral, «soberbia». §7Yo lo llamo física, solo que más rápida."),
     ("🦾 ¿Qué le pasó a tu brazo?", ROJO, "El precio",
      acc("Se mira la mano de metal. Abre y cierra los dedos, despacio") + EW +
      "Intentamos traer de vuelta a nuestra madre. Mi hermano y yo. Éramos críos y creíamos que la alquimia lo podía todo.\n\n"
      "§cEl precio fue una pierna. Luego un brazo.§r Mi hermano lo perdió todo: su alma vive atada a una armadura vacía.\n\n"
      "§7Hay cosas que no se pueden devolver. Lo aprendí de la peor manera."),
     ("🛡 ¿Dónde está tu hermano?", ORO, "Alphonse",
      acc("Señala hacia la puerta con la barbilla, con una media sonrisa") + EW +
      "Por ahí. Es esa armadura enorme que todos creen que soy yo. §7Ja. Ja. Muy gracioso.§r\n\n"
      "Estoy en el Gremio porque los encargos llevan a ruinas viejas, y en las ruinas viejas a veces hay §6libros que la Torre no ha tocado§r. Busco una forma de devolverle su cuerpo.\n\n"
      "§7Si encuentras algo escrito con círculos raros... tráemelo. Te pago bien.")],
    "Suerte con lo de tu hermano.",
    acc("Se cruza de brazos, pensativo") + EW +
    "Ahora mismo estoy descifrando un manuscrito. Cuando sepa dónde está lo que busco, necesitaré a alguien que me cubra las espaldas. §7Y que no haga chistes de altura.",
    ["§e¡NO SOY BAJITO!", "Para obtener algo, hay que dar algo del mismo valor.", "*dibuja un círculo de transmutación con tiza*", "§7Al, ¿dónde te has metido?"])

# 4 ---------------- ICHIGO ----------------
IC = P_("6", "Ichigo")
npc(4, "075c3cea-0c54-42b7-bece-cbdc9f902f8e", "ichigo_kurosaki", "Ichigo", "minecraft:item.trident.return",
    acc("Un muchacho de pelo naranja, con el ceño fruncido de forma permanente y una espada enorme y negra a la espalda, mira fijamente a un rincón vacío") + IC +
    "...¿Tú también lo ves? No, claro que no. Da igual.\n\n§7¿Qué quieres?",
    [("👻 ¿Qué estabas mirando?", MORADO, "Los espíritus",
      acc("Se rasca la cabeza, incómodo") + IC +
      "A una señora. Lleva tres días en ese rincón. Murió en el camino del norte y no sabe que está muerta.\n\n"
      "Veo espíritus desde que era pequeño. §5Los que no se van§r. Algunos solo están perdidos. Otros... se pudren por dentro y se convierten en cosas con hambre.\n\n"
      "§7A los primeros los acompaño. A los segundos los corto."),
     ("🗡 ¿Para qué es esa espada?", ROJO, "La espada",
      acc("Desenvaina a medias. La hoja negra parece absorber la luz de alrededor") + IC +
      "No es para cortar carne. Es para cortar lo que la gente no ve. Alguien me la dio para proteger a los míos cuando yo no podía hacerlo.\n\n"
      "§cA veces me habla.§r Y a veces hay otra voz dentro de mí, una que se ríe cuando peleo. §7No le hago caso. Casi nunca."),
     ("✝ ¿Qué opinas de la Catedral?", AZUL, "La Catedral",
      acc("Se encoge de hombros") + IC +
      "El Sumo Sacerdote es buena gente. Su agua bendita funciona con los muertos que caminan. Pero con los espíritus que de verdad tienen hambre... §fhace falta algo más que rezar§r.\n\n"
      "Alguna vez le he llevado almas perdidas al altar. Las velas las ayudan a irse tranquilas.\n\n"
      "§7No se lo digas, pero me cae mejor de lo que admito.")],
    "Cuídate, Ichigo.",
    acc("Vuelve a mirar al rincón vacío") + IC +
    "Si en algún encargo te topas con un sitio donde la gente desaparece y nadie sabe por qué, ven a buscarme. §7Eso suele ser cosa mía.",
    ["§6...Tsk.", "*mira fijamente un rincón vacío*", "No me gusta pelear. Me gusta proteger.", "§7Esa señora sigue ahí..."])

# 5 ---------------- QIFREY ----------------
QI = P_("b", "Qifrey")
npc(5, "0bc3f872-6a95-497c-9cbc-277975446f88", "qifrey", "Qifrey", "minecraft:item.book.page_turn",
    acc("Un hombre esbelto, de sombrero de ala ancha y un parche discreto sobre un ojo, dibuja un pequeño símbolo con pluma y tinta en el aire. Se convierte en una mariposa de luz") + QI +
    "Bienvenido. Disculpa, estaba enseñando a esta mariposa a volar hacia la ventana. §7No se le da muy bien.§r\n\n§7¿En qué puedo ayudarte?",
    [("✒ ¿Magia con tinta?", AZUL, "La magia dibujada",
      acc("Te muestra la pluma y un frasco de tinta oscura") + QI +
      "La magia no está en la sangre, ni en el éter, ni en las oraciones. §bEstá en el trazo.§r Quien sabe dibujar el símbolo correcto, puede hacer que el agua fluya o que el viento sople.\n\n"
      "Por eso es peligrosa: cualquiera puede aprenderla. Y por eso hay quien prefiere que §7nadie la aprenda§r.\n\n"
      "§7Doy clases en el Gremio a quien quiera escuchar. Despacio. Con paciencia."),
     ("🏛 ¿Y la Torre de Valyria?", MORADO, "La Torre",
      acc("Sonríe con amabilidad. Una amabilidad muy bien medida") + QI +
      "Respeto a la Alta Concordia. Ellos también entienden el poder de la tinta... §fsobre todo el de borrarla§r.\n\n"
      "Un registro alterado, una línea tachada, un archivo sellado. Eso también es magia, ¿no crees? §7La más antigua de todas: decidir qué se recuerda.§r\n\n"
      "§7Pero eso son cosas de mayores. ¿Quieres ver otra mariposa?"),
     ("👁 ¿Qué le pasó a tu ojo?", ROJO, "El ojo",
      acc("Se toca el parche con la punta de los dedos. Su sonrisa no cambia, pero sus ojos sí") + QI +
      "Unos magos con sombreros de ala vuelta. Prohibidos. Usan la magia en el cuerpo de las personas. §cYo era un niño.§r\n\n"
      "Desde entonces los busco. Con calma. Tengo muchos alumnos, y los alumnos ven cosas, oyen cosas...\n\n"
      "§7No me mires así. Solo soy un maestro. ...Uno que no olvida.")],
    "Gracias, maestro.",
    acc("Guarda la pluma en el bolsillo del pecho") + QI +
    "Más adelante necesitaré a alguien que me ayude a recuperar unos cuadernos de magia que han desaparecido. §7Alguien discreto. Que no pregunte demasiado por qué los quiero.§r",
    ["§b*dibuja una mariposa de luz en el aire*", "La magia está en el trazo.", "§7Con paciencia, todo se aprende.", "*se ajusta el sombrero y sonríe*"])

# 6 ---------------- DANTE ----------------
DA = P_("4", "Dante")
npc(6, "3f68e667-0e9d-4eed-912e-5343f2cbacdb", "dante_sparda", "Dante", "minecraft:entity.blaze.shoot",
    acc("Un hombre de abrigo rojo, pelo blanco y dos pistolas en el cinto tiene los pies encima de la mesa. Está comiendo una tarta de fresas con total tranquilidad") + DA +
    "Si vienes por un trabajo, pasa. Si vienes a cobrarme algo... §4no estoy§r.\n\n§7¿Y bien?",
    [("😈 ¿A qué te dedicas?", ROJO, "Cazador de demonios",
      acc("Hace girar una pistola en el dedo") + DA +
      "Cazo demonios. Por dinero, por diversión y porque alguien tiene que hacerlo. Si algo con cuernos aparece en tu sótano, §4yo soy tu hombre§r.\n\n"
      "El Gremio me pasa los encargos que nadie quiere tocar. §7Los que huelen a azufre.§r\n\n"
      "§7Eso sí: cobro por adelantado. Y en tarta de fresas, si puede ser."),
     ("⚔ ¿Y esa espada tan grande?", MORADO, "La herencia",
      acc("Mira la espada que tiene apoyada en la pared con algo parecido al cariño") + DA +
      "Era de mi padre. Un demonio que un día decidió que los humanos merecían la pena y se puso de su lado.\n\n"
      "§5Así que sí: soy medio demonio.§r No me mires así. La mitad buena es la que paga las facturas.\n\n"
      "§7Tengo un hermano gemelo que eligió la otra mitad. Si algún día ves a alguien igual que yo, pero de azul y sin sentido del humor... corre."),
     ("🌑 ¿Hay demonios en Eldoria?", ORO, "Lo que huele a azufre",
      acc("Deja la tarta. Por una vez, se pone serio") + DA +
      "Hay algo debajo de esta ciudad que huele mucho a lo que yo cazo. §4Muy viejo. Muy grande.§r Y alguien lo tiene sujeto con una cerradura que no me inspira ninguna confianza.\n\n"
      "Y luego están esas llaves viejas que aparecen en los caminos con olor a Nether...\n\n"
      "§7No te preocupes. Si se suelta, lo saludaré primero. Me gusta presentarme.")],
    "Disfruta la tarta, Dante.",
    acc("Se estira en la silla, perezoso") + DA +
    "Ahora mismo no hay nada que valga la pena. Cuando aparezca algo con cuernos, alas y mal genio, avísame. §7Y trae pizza. O tarta. Me vale cualquiera de las dos.",
    ["§4¡Jackpot!", "*come tarta de fresas con los pies encima de la mesa*", "§7Este trabajo me va a matar... de aburrimiento.", "Cobro por adelantado, ¿eh?"])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(D), min(D), max(D))
