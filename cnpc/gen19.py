# -*- coding: utf-8 -*-
# Aventureros del Gremio (II): 13 protagonistas de anime adaptados al lore de Eldoria.
# Cada NPC usa un bloque de 6 IDs desde 10030: raiz, 3 temas de lore, encargos (gancho para misiones) y 1 libre.
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros2"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []

def npc(i, uuid, nombre, pref, sonido, intro, temas, despedida, encargo, lineas):
    b = 10030 + i * 6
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
    APPLY.append({"uuid": uuid, "name": nombre, "dialog": R, "lines": lineas})

def P_(color, n): return "§%s§l%s:§r " % (color, n)
def acc(t): return "§7§o(" + t + ")§r\n\n"

# 0 ---------------- SUNG JIN-WOO ----------------
JW = P_("8", "Jin-Woo")
npc(0, "9c53ae26-9864-4a91-a6bb-5081d12d5a00", "Jin-Woo", JW, "minecraft:entity.phantom.flap",
    acc("Un joven de abrigo negro, apoyado en la pared. Su sombra en el suelo no se mueve igual que él") + JW +
    "...\n\nHabla. No tengo todo el día.",
    [("🌑 Tu sombra... se ha movido sola", MORADO, "Las sombras",
      acc("Mira al suelo. La sombra se estira, como un perro que reconoce a su amo") + JW +
      "Lo que cae ante mí no siempre se queda en el suelo. Algunos se levantan... y me siguen.\n\n"
      "§8Soldados, bestias, incluso un caballero que juró matarme.§r No son esclavos. Son lo que queda de su voluntad de luchar.\n\n"
      "§7No te preocupes. Los míos no muerden si no se lo ordeno."),
     ("⚔ Dicen que eras el más débil del Gremio", ROJO, "El más débil",
      acc("Por primera vez, algo parecido a una sonrisa") + JW +
      "Lo era. Licencia del rango más bajo. Los demás me llamaban §7«el que siempre vuelve herido»§r.\n\n"
      "Hasta que entré en una mazmorra que tenía §cotra mazmorra debajo§r. De los que bajamos, volvimos pocos. Yo volví distinto.\n\n"
      "§7No me preguntes qué pasó allí. Pregúntate qué harías tú si te dieran una segunda oportunidad."),
     ("🗝 ¿Qué hay en las mazmorras dobles?", ORO, "Mazmorras dobles",
      acc("Se aparta de la pared. Su voz baja") + JW +
      "Algunas guaridas tienen un fondo falso. Una puerta que no debería estar. Estatuas que te miran.\n\n"
      "§6Si ves reglas escritas en la piedra, cúmplelas.§r Todas. Al pie de la letra.\n\n"
      "§7Y si la puerta de salida se cierra sola... no entres en pánico. El pánico es lo que ellas quieren.")],
    "Nos vemos, Jin-Woo.",
    acc("Te observa un largo rato, como si midiera tu fuerza") + JW +
    "Todavía no. Lo que yo cazo te mataría antes de que pudieras gritar.\n\n"
    "§7Gana rango. Haz encargos de Edergart. Cuando tu sombra pese algo, vuelve.",
    ["...", "§8Levantaos.", "Más fuerte. Aún no es suficiente.", "§7*su sombra se mueve sola*"])

# 1 ---------------- NAOFUMI IWATANI ----------------
NA = P_("2", "Naofumi")
npc(1, "c7bd0867-7feb-4ea2-8b8c-38cc59e41180", "Naofumi", NA, "minecraft:item.shield.block",
    acc("Un joven de capa verde y escudo en el brazo te mira con desconfianza, sin soltar la bolsa de monedas") + NA +
    "Si vienes a venderme algo, no me interesa. Si vienes a acusarme de algo, llegas tarde: ya lo hizo media capital.\n\n§7¿Qué quieres?",
    [("🛡 ¿Por qué solo llevas un escudo?", AZUL, "El escudo",
      acc("Levanta el brazo. El escudo no se separa de él") + NA +
      "Porque no me sale de los huesos soltarlo. Literalmente.\n\n"
      "No puedo blandir una espada. Lo he intentado. Así que hago lo que sé: §bme pongo delante§r. Encajo el golpe para que otro no tenga que hacerlo.\n\n"
      "§7Un escudo no gana batallas. Pero sin él, nadie vuelve de ellas."),
     ("⚖ ¿De qué te acusaron?", ROJO, "La acusación",
      acc("Aprieta la mandíbula") + NA +
      "De algo que no hice. Una noble de la capital juró en mi contra, y en una mañana perdí el dinero, el nombre y a quienes creía mis compañeros.\n\n"
      "§cNadie me preguntó.§r Ni un solo juez.\n\n"
      "El Gremio fue el único sitio que me dio trabajo sin preguntar por los rumores. §7Por eso sigo aquí. Por eso, y porque es neutral: no le debo nada a ninguna casa."),
     ("🍲 Dicen que cocinas bien", VERDE, "Cocina y comercio",
      acc("Se encoge de hombros, pero se le nota orgulloso") + NA +
      "Cuando nadie te vende comida, aprendes a cocinar lo que cazas. Y cuando nadie te compra, aprendes a regatear.\n\n"
      "§aQuerricus§r dice que mis guisos no tienen alma. Yo digo que llenan el estómago y cuestan la mitad.\n\n"
      "§7Consejo gratis, que no doy muchos: nunca pagues el primer precio. A nadie.")],
    "Que te vaya bien, Naofumi.",
    acc("Te mira de arriba abajo, calculando") + NA +
    "¿Trabajo? Puede. Pero primero tengo que saber si eres de fiar. La última vez que confié en alguien a ciegas, acabé en una celda.\n\n"
    "§7Vuelve cuando tengas tu licencia y un par de encargos limpios. Entonces hablaremos de precio.",
    ["¿Y tú qué miras?", "§aNo confío en nadie... salvo en mi escudo.", "Ese precio es un robo.", "Si vas a atacar, apunta a mí."])

# 2 ---------------- BELL CRANEL ----------------
BE = P_("f", "Bell")
npc(2, "787ee7c7-9d0c-4a96-a3f3-36598757c0de", "Bell", BE, "minecraft:entity.rabbit.ambient",
    acc("Un muchacho de pelo blanco y ojos rojos da un respingo al verte, y luego sonríe con toda la cara") + BE +
    "¡Ah! ¡Hola! P-perdona, no te había visto. Soy Bell. ¡Aventurero del Gremio! Bueno... desde hace poco.\n\n§7¿Puedo ayudarte en algo?",
    [("⭐ ¿Por qué te hiciste aventurero?", ORO, "Su sueño",
      acc("Se rasca la nuca, colorado") + BE +
      "Mi abuelo me contaba historias de héroes. De los que salvaban aldeas y encontraban el amor en lo más hondo de una mazmorra...\n\n"
      "§6Quiero ser uno de esos.§r Ya sé que suena tonto.\n\n"
      "§7Pero si no lo intento, ¿quién me lo va a contar a mí?"),
     ("🗡 He oído que alguien te salvó la vida", ROJO, "La espadachina",
      acc("Se pone rojo hasta las orejas") + BE +
      "¡¿T-te lo han contado?! Un minotauro me acorraló en los túneles de abajo. Ya me veía muerto... y entonces ella lo partió en dos de un solo tajo.\n\n"
      "Una espadachina de pelo dorado. Ni siquiera sé si sabe mi nombre.\n\n"
      "§7Algún día seré lo bastante fuerte para estar a su lado. ¡No para que me salve otra vez!"),
     ("📈 Dicen que mejoras muy rápido", AZUL, "Crecer",
      acc("Mira sus manos, llenas de callos nuevos") + BE +
      "¿Sí? A veces yo también lo noto. Es como si cada vez que deseo algo con todas mis fuerzas... el cuerpo me respondiera.\n\n"
      "Pero no es magia. Es §bentrenar hasta caer§r y levantarse otra vez.\n\n"
      "§7Cynan dice que soy un conejo con suerte. Yo prefiero pensar que soy un conejo que no se rinde.")],
    "¡Ánimo, Bell!",
    acc("Se le iluminan los ojos") + BE +
    "¡¿Quieres que te ayude?! ¡Digo... que te acompañe! Ahora mismo Edergart solo me deja limpiar las guaridas pequeñas...\n\n"
    "§7Pero cuando tenga algo de verdad, ¡serás el primero en saberlo! ¡Te lo prometo!",
    ["¡Hoy seré más fuerte que ayer!", "§f¿L-la habéis visto pasar por aquí?", "¡Un héroe nunca huye!... casi nunca.", "*bosteza* Otra noche entrenando..."])

# 3 ---------------- MEGUMIN ----------------
ME = P_("c", "Megumin")
npc(3, "92a0fb60-83d2-41db-9f81-ed48cb53fd08", "Megumin", ME, "minecraft:entity.generic.explode",
    acc("Una chica de sombrero puntiagudo y parche en el ojo extiende la capa de golpe y alza el bastón") + ME +
    "¡Contempla! ¡Soy §cMegumin§r, archimaga suprema, maestra de la magia más poderosa jamás conocida: §c§lla Explosión§r!\n\n"
    "§7...¿Y tú quién eres?",
    [("💥 ¿Qué es la magia de Explosión?", ROJO, "La Explosión",
      acc("Le brilla el ojo bajo el parche") + ME +
      "¡La cumbre del arte arcano! Un solo conjuro capaz de borrar una colina del mapa. Ni escudos, ni muros, ni dragones.\n\n"
      "§c¡Todo cae ante la Explosión!§r\n\n"
      "§7...Eso sí, después de lanzarla me quedo tirada en el suelo sin poder moverme. Alguien tiene que llevarme a casa."),
     ("🏛 ¿Qué opinan los de la Torre?", MORADO, "La Torre",
      acc("Hincha los mofletes, ofendida") + ME +
      "¡Esos viejos de la Torre dicen que es «un desperdicio de maná»! ¡Que debería aprender hechizos útiles, como abrir cerraduras o encender chimeneas!\n\n"
      "§5¡Bah!§r Una maga que se conforma con lo útil nunca alcanzará lo sublime.\n\n"
      "§7Me revocaron el permiso para practicar dentro de la ciudad. Dos veces. Por eso entré en el Gremio."),
     ("🔢 ¿Cuántas explosiones lanzas al día?", ORO, "Una al día",
      acc("Levanta un dedo, solemne") + ME +
      "Una. §6Exactamente una.§r Ni una más. Mi cuerpo no aguanta otra.\n\n"
      "Pero esa una... ¡ah, esa una es perfecta! Cada día salgo al campo y la lanzo contra una roca distinta. La puntúo del uno al cien.\n\n"
      "§7Ayer fue un noventa y dos. El viento me quitó puntos.")],
    "¡Adiós, archimaga!",
    acc("Se ajusta el sombrero con aire dramático") + ME +
    "¿Un encargo? ¡Por supuesto! ¡Señálame el castillo maldito y yo lo reduciré a cenizas!\n\n"
    "§7...¿No hay ninguno? Bah. Edergart dice que no puede mandarme a ningún sitio con edificios cerca. Vuelve cuando tengas algo GRANDE que volar.",
    ["§c¡EXPLOSIÓN!", "¡Mi magia no conoce rival!", "*se tambalea* Creo que he gastado el maná del día...", "¿Alguien ha visto una roca bonita?"])

# 4 ---------------- GABIMARU ----------------
GA = P_("7", "Gabimaru")
npc(4, "6ad8df8d-badb-48cc-bb86-ad10d81bd993", "Gabimaru", GA, "minecraft:entity.blaze.shoot",
    acc("Un hombre de pelo oscuro, sentado con las piernas cruzadas, te mira sin expresión ninguna") + GA +
    "Me llaman §7«el Vacío»§r. No siento nada. No me importa nada.\n\n§7...¿Qué quieres?",
    [("⛓ ¿Por qué estás en el Gremio?", ROJO, "La condena",
      acc("Mira sus muñecas. Aún tienen las marcas de unas cadenas") + GA +
      "Me condenaron a muerte. Lo intentaron todo: la horca, el hacha, la hoguera. §cNada funcionó.§r\n\n"
      "Así que me ofrecieron un trato: un indulto a cambio de servir al Gremio en los encargos que nadie más acepta.\n\n"
      "§7Acepté. No porque me importe vivir. Porque... tengo que volver a un sitio."),
     ("🌸 ¿A qué sitio tienes que volver?", MORADO, "Su esposa",
      acc("Se queda callado. Luego, casi sin querer, sonríe") + GA +
      "...Hay una mujer esperándome. En una aldea pequeña, lejos de aquí.\n\n"
      "Ella me enseñó a comer despacio, a mirar el cielo, a dormir sin un cuchillo bajo la almohada.\n\n"
      "§7Yo no siento nada, ¿entiendes? Es solo que... prometí volver. Y un shinobi cumple sus promesas."),
     ("🔥 ¿Qué técnicas usas?", ORO, "El arte shinobi",
      acc("Junta las manos. Se oye un chasquido y por un instante sus dedos humean") + GA +
      "Fuego que sale del propio cuerpo. Cuerpo que se mueve antes de que lo veas. Y paciencia: §6la mitad de un asesinato es esperar§r.\n\n"
      "§7Pero eso ya no lo hago. Ahora solo cazo monstruos. Los monstruos no tienen familia que llore.")],
    "Que vuelvas pronto con ella.",
    acc("Se levanta sin hacer ningún ruido") + GA +
    "Los encargos que me dan a mí nadie más los quiere. Te matarían.\n\n"
    "§7Cuando Edergart te dé uno de esos y no sepas cómo terminarlo... búscame. Puede que te ayude. Puede que no.",
    ["Soy el Vacío.", "§7...", "Tengo que volver.", "*mira al horizonte, en silencio*"])

# 5 ---------------- ASTA ----------------
AS = P_("6", "Asta")
npc(5, "9fe32e6d-5e3b-4bfa-9567-bd6cad76a2a0", "Asta", AS, "minecraft:entity.player.attack.strong",
    acc("Un chico bajito y musculoso, con una espada enorme y negra a la espalda, se planta delante de ti gritando") + AS +
    "¡¡HOLA!! ¡Soy ASTA! ¡Y algún día seré el §6§lGran Maestre del Gremio§r!\n\n§7¡¿Has venido a echar un pulso?!",
    [("✖ ¿Es verdad que no tienes magia?", ROJO, "Sin magia",
      acc("Se cruza de brazos, muy serio... durante un segundo") + AS +
      "¡Ni una gota! Nací sin maná. En mi aldea todos se reían. «¿Un aventurero sin magia? ¡Ja!»\n\n"
      "§c¡Pues me da igual!§r Si no tengo magia, entreno el doble. Si me tumban, me levanto. ¡Y si me tumban otra vez, me levanto otra vez!\n\n"
      "§7¡Rendirse no es mi magia! ¡Esa sí la tengo!"),
     ("⚔ ¿Qué espada es esa?", MORADO, "La espada negra",
      acc("La desenvaina. Es más grande que él, y parece que se trague la luz") + AS +
      "¡La encontré en un grimorio viejo, en las ruinas de una torre! Bueno, la espada salió del libro. No preguntes, ¡yo tampoco lo entiendo!\n\n"
      "Lo único que sé es que §5corta la magia§r. Hechizos, maldiciones, barreras... ¡zas!\n\n"
      "§7Los de la Torre quisieron estudiarla. Les dije que se pusieran a la cola."),
     ("👑 ¿Por qué quieres ser Gran Maestre?", ORO, "Su sueño",
      acc("Aprieta el puño y se le ponen los ojos brillantes") + AS +
      "¡Porque el Gran Maestre decide quién protege a quién! Y yo quiero que nadie, §6NADIE§r, se quede sin protección por haber nacido pobre o sin magia.\n\n"
      "§7Edergart dice que el Gremio no es una competencia... ¡Vale! Pues no compito. ¡Solo llego primero!")],
    "¡Suerte, Asta!",
    acc("Da un salto") + AS +
    "¡¿UN ENCARGO?! ¡¡SÍ!! ¡¿Contra quién?! ¡¿Un dragón?! ¡¿Un demonio?! ¡¿Un ejército entero?!\n\n"
    "§7...Ah, que aún no hay. Bueno, ¡pues entreno mientras tanto! ¡Vuelve pronto y lo partimos todo juntos!",
    ["§6¡¡NO ME VOY A RENDIR!!", "¡Seré Gran Maestre!", "¡Mil flexiones más!", "¡La magia no lo es todo!"])

# 6 ---------------- YUJI ITADORI ----------------
YU = P_("c", "Yuji")
npc(6, "fabdf920-767e-4fd9-954e-d7572bd4e949", "Yuji", YU, "minecraft:entity.player.attack.knockback",
    acc("Un chico de pelo rosado y sudadera remendada te saluda con la mano, muy animado") + YU +
    "¡Eh, qué tal! Soy Yuji. Aventurero, más o menos. Me dedico a lo de las §cmaldiciones§r.\n\n§7¿Te puedo ayudar?",
    [("☠ ¿Qué son las maldiciones?", MORADO, "Las maldiciones",
      acc("Se pone serio") + YU +
      "Cuando mucha gente siente miedo, odio o pena en un mismo sitio... §5eso se queda pegado a las piedras§r. Y a veces se levanta y anda.\n\n"
      "Los cementerios, las mazmorras donde murió mucha gente, las casas abandonadas. Ahí es donde aparecen.\n\n"
      "§7No se van con agua bendita, como los zombis. Hay que pegarles muy fuerte. Eso se me da bien."),
     ("👁 Dicen que llevas algo dentro", ROJO, "Lo que lleva dentro",
      acc("Se toca la mejilla. Por un segundo, te parece ver una boca abrirse en su piel... y cerrarse") + YU +
      "...Sí. Hace tiempo me tragué algo que no debía. Un dedo seco, de un rey de las maldiciones muy antiguo. Larga historia.\n\n"
      "§cAhora vive aquí dentro.§r Casi siempre está dormido.\n\n"
      "§7Si algún día me oyes hablar con otra voz... aléjate. Y avisa al Sumo Sacerdote. Por favor."),
     ("🕯 ¿Por qué ayudas a la gente?", ORO, "Su abuelo",
      acc("Sonríe, un poco triste") + YU +
      "Mi abuelo me dijo una cosa antes de morir: que ayudara a la gente. A toda la que pudiera. §6Y que cuando me llegara la hora, no muriera solo.§r\n\n"
      "Así que eso hago.\n\n§7Encendí una vela por él en el altar de la Catedral. Si pasas por allí, es la amarilla de la izquierda.")],
    "¡Cuídate, Yuji!",
    acc("Se estira, haciendo crujir los nudillos") + YU +
    "¡Me apunto a lo que sea! Aunque Edergart dice que primero tiene que confirmar que ese «inquilino» mío no se va a despertar a mitad de un encargo...\n\n"
    "§7Cuando me den luz verde, te aviso. ¡Iremos juntos!",
    ["¡Ayudaré a todos los que pueda!", "§c...", "¿Alguien quiere entrenar un rato?", "*se toca la cara, nervioso*"])

# 7 ---------------- SATORU GOJO ----------------
GO = P_("b", "Gojō")
npc(7, "3f809c57-5361-477a-817c-8659dbf31e10", "Satoru Gojō", GO, "minecraft:block.amethyst_block.chime",
    acc("Un hombre altísimo, de pelo blanco y con una venda negra sobre los ojos, te saluda con dos dedos y una sonrisa enorme") + GO +
    "¡Yo! Tranquilo, tranquilo, no hace falta que te arrodilles. Ya sé que soy §b§lel más fuerte§r.\n\n§7¿En qué puedo iluminarte hoy?",
    [("💪 ¿El más fuerte? ¿De verdad?", AZUL, "El más fuerte",
      acc("Extiende la mano. Una gota de lluvia se queda flotando a un dedo de su palma, sin llegar a tocarla") + GO +
      "Nada me toca si yo no quiero. Ni flechas, ni espadas, ni dragones. §bHay un espacio infinito entre ellos y yo.§r\n\n"
      "¿Presumido? Puede. ¿Mentiroso? Nunca.\n\n"
      "§7Aunque, entre tú y yo, ser el más fuerte es bastante aburrido. Nadie te invita a las fiestas."),
     ("🎭 ¿Por qué llevas los ojos vendados?", MORADO, "La venda",
      acc("Se levanta un poco la venda. Debajo, unos ojos de un azul imposible. Te mareas solo de mirarlos") + GO +
      "Porque estos ojos lo ven §5todo§r. Cada hilo de maná, cada mentira, cada paso que vas a dar antes de que lo des. Agota.\n\n"
      "Ah, y no, antes de que preguntes: §cno tengo nada que ver con esa gente del ojo que se oye por ahí§r. Lo mío es al revés. Yo me tapo los ojos; ellos fingen que no ven.\n\n"
      "§7Si alguna vez te cruzas con uno, me lo cuentas. Tengo curiosidad."),
     ("📚 ¿Enseñas a los novatos?", ORO, "El maestro",
      acc("Sonríe de verdad, sin postureo") + GO +
      "Es lo único que me tomo en serio. §6Los fuertes de mañana son los novatos de hoy.§r Si yo me quedo solo arriba, Eldoria se cae el día que yo falte.\n\n"
      "Bell, Yuji, ese crío de Asta... todos van a superarme. Bueno, casi.\n\n"
      "§7Si quieres que te enseñe algo, vuelve cuando no te tiemblen las piernas al verme.")],
    "Hasta luego, presumido.",
    acc("Se rasca la barbilla") + GO +
    "¿Un encargo? Lo que hago yo te borraría del mapa, y la burocracia del Gremio me mataría a mí.\n\n"
    "§7Pero tengo algo pensado para alumnos prometedores. Ve haciendo méritos. Te estaré observando... bueno, más o menos.",
    ["§b¿Por qué te preocupas? Soy el más fuerte.", "Qué aburrido es ganar siempre.", "*se ajusta la venda, sonriendo*", "¿Alguien ha traído dulces?"])

# 8 ---------------- TOJI FUSHIGURO ----------------
TO = P_("8", "Toji")
npc(8, "09bef4b9-027a-4568-a608-a85d1260eab3", "Toji", TO, "minecraft:entity.player.attack.sweep",
    acc("Un hombre corpulento, con una cicatriz en la boca, cuenta monedas sin mirarte") + TO +
    "Si es por trabajo, el precio está en la puerta. Si es por charla, también cobro.\n\n§7Habla rápido.",
    [("💰 ¿Solo te importa el dinero?", ORO, "El dinero",
      acc("Por fin te mira. Una mirada que pesa") + TO +
      "El dinero no miente. La gente, sí. Los nobles, los sacerdotes, los magos de la Torre... todos te hablan de honor y te pagan con promesas.\n\n"
      "§6Yo cobro por adelantado.§r Y cumplo. Eso me hace más honrado que la mitad de la capital.\n\n"
      "§7El Gremio me da licencia y me deja en paz. Con eso me basta."),
     ("✖ Dicen que no tienes ni una pizca de maná", ROJO, "Sin maná",
      acc("Suelta una risa seca") + TO +
      "Ni una. Mi familia era de grandes magos y me trataron como basura por eso.\n\n"
      "§cA cambio, mi cuerpo hace lo que el suyo no podía.§r Ningún hechizo me detecta. Ninguna barrera me nota. Ningún mago me ve llegar.\n\n"
      "§7He cazado magos por encargo. Muchos se creían intocables. Ninguno lo era."),
     ("👨‍👦 ¿Tienes familia?", MORADO, "Su hijo",
      acc("Tarda en contestar. Guarda las monedas") + TO +
      "...Tengo un hijo. En algún sitio. Lo dejé con gente que lo cuidará mejor de lo que yo podría.\n\n"
      "§7No me mires así. No soy un buen hombre. Pero no soy tan idiota como para creer que mi vida es sitio para un crío.\n\n"
      "§5Fin de la conversación.")],
    "Hasta otra, Toji.",
    acc("Se encoge de hombros") + TO +
    "Yo no reparto trabajo. Lo cobro.\n\n"
    "§7Si un día necesitas que alguien haga algo que el Gremio no puede firmar... ven con oro. Mucho oro. Y no me digas para qué es.",
    ["Págame primero.", "§8Los magos se creen intocables.", "*cuenta monedas en silencio*", "Hoy no trabajo gratis."])

# 9 ---------------- FRIEREN ----------------
FR = P_("a", "Frieren")
npc(9, "b79cbe2d-2e22-433f-85ec-786173940fdf", "Frieren", FR, "minecraft:block.enchantment_table.use",
    acc("Una elfa de pelo blanco recogido en dos coletas lee un grimorio viejísimo. Tarda un rato en levantar la vista") + FR +
    "Ah. Hola. Perdona, estaba con un hechizo interesante.\n\n§7¿Querías algo?",
    [("📖 ¿Qué hechizo estás leyendo?", VERDE, "Hechizos inútiles",
      acc("Te enseña la página, muy seria") + FR +
      "Uno para que las flores crezcan en forma de campo entero. Otro para quitar el óxido de las estatuas. Y este, mi favorito: §apara encontrar la mejor fruta de un árbol§r.\n\n"
      "Los de la Torre dicen que coleccionar hechizos así es perder el tiempo.\n\n"
      "§7Yo tengo mucho tiempo. Y la gente sonríe más con las flores que con las bolas de fuego."),
     ("🍃 ¿Eres... una elfa?", ORO, "Los elfos",
      acc("Asiente despacio. Su voz no cambia, pero sus ojos sí") + FR +
      "Sí. Quedamos pocos en Eldoria. §6Muy pocos.§r Los bosques donde nací ya no existen.\n\n"
      "No sé quién es el culpable de todo, y he dejado de buscarlo con prisa. Los elfos vivimos mucho; la venganza, en cambio, envejece mal.\n\n"
      "§7Si encendiste una vela verde en la Catedral... gracias. Las he visto. No sabía que alguien aún se acordaba."),
     ("🗡 ¿Con quién viajabas antes?", AZUL, "El héroe",
      acc("Cierra el grimorio") + FR +
      "Con un héroe. Un humano. Viajamos diez años juntos y derrotamos a algo muy grande. Luego cada uno siguió su camino.\n\n"
      "Cincuenta años después fui a verle. Ya era un anciano. §bMurió poco después.§r\n\n"
      "§7Me di cuenta de que en diez años no me molesté en conocerle de verdad. Por eso estoy en el Gremio. Quiero aprender a conocer a la gente antes de que se vaya.")],
    "Que encuentres tu hechizo, Frieren.",
    acc("Lo piensa con calma. Mucha calma") + FR +
    "Ahora mismo no. Estoy buscando un grimorio que se perdió en unas ruinas élficas, pero aún no sé dónde están.\n\n"
    "§7Cuando lo sepa, quizá necesite compañía. Los humanos sois buenos encontrando cosas. Somos lentas, las elfas.",
    ["Ah. Un hechizo nuevo.", "§aDiez años no son tanto tiempo...", "*bosteza y sigue leyendo*", "Los humanos pasáis muy rápido."])

# 10 ---------------- CID KAGENOU ----------------
CI = P_("8", "Cid")
npc(10, "d104eec4-fe98-4334-9039-78c528d55199", "Cid", CI, "minecraft:entity.enderman.teleport",
    acc("Un chico normal y corriente, de los que no recordarías al día siguiente, te saluda con timidez exagerada") + CI +
    "Ah, hola. Yo solo soy Cid, un aventurero de lo más normal. De relleno. Nada interesante que ver aquí.\n\n"
    "§8§o(Por un instante, su sombra lleva una capa larga que él no lleva)§r",
    [("🌑 Tú no eres tan normal, ¿verdad?", MORADO, "La eminencia",
      acc("Mira a los lados. Baja la voz. Su tono cambia por completo") + CI +
      "...Has sido perspicaz. Muy bien. Pocos lo ven.\n\n"
      "§8Hay quienes actúan a la luz del día, con títulos y estandartes. Y hay quienes actúan desde las sombras, sin nombre, decidiendo el destino de reinos enteros.§r\n\n"
      "§7Yo soy de los segundos. ...O eso me gusta creer. No se lo cuentes a nadie. Sobre todo a Edergart. Me pone tareas de limpieza."),
     ("👁 ¿Sabes algo de la Orden del Ojo Ciego?", ROJO, "La conspiración",
      acc("Se le iluminan los ojos de emoción") + CI +
      "¡¿También has oído hablar de ella?! Perfecto. Perfecto...\n\n"
      "Verás, yo me inventé una organización secreta malvada para tener a alguien contra quien conspirar. Le puse un culto antiguo, un símbolo, sectarios... §cy ahora resulta que existe de verdad§r.\n\n"
      "§7Será casualidad. Sí. Seguramente me copiaron la idea. Muy poco original por su parte."),
     ("⚔ ¿Por qué un aventurero de relleno?", AZUL, "El disfraz",
      acc("Recupera la sonrisa bobalicona al instante") + CI +
      "¡Porque es el disfraz perfecto! Nadie sospecha del chico que tropieza en las mazmorras fáciles y pide ayuda a gritos.\n\n"
      "§7Mientras tanto, de noche... bueno. Digamos que algunas guaridas aparecen limpias por la mañana y nadie sabe quién fue.")],
    "Lo que tú digas, Cid.",
    acc("Se pone de pie lentamente, con una teatralidad que no viene a cuento") + CI +
    "§8Cuando llegue la hora, la sombra te llamará. Hasta entonces, finge que no me conoces.§r\n\n"
    "§7...Y si Edergart pregunta, estoy barriendo el sótano.",
    ["Solo soy un aventurero normal.", "§8Yo soy... la sombra.", "*tropieza a propósito*", "Muy sospechoso. Me encanta."])

# 11 ---------------- GUTS ----------------
GU = P_("4", "Guts")
npc(11, "eb9f2978-190a-43de-a081-c67ea990a379", "Guts", GU, "minecraft:entity.iron_golem.attack",
    acc("Un guerrero enorme, con un brazo de hierro y una espada que más parece un trozo de muralla, ni se molesta en girarse") + GU +
    "Si vas a hablar, habla. Si vas a pelear, pelea. Pero no me hagas perder la tarde.",
    [("🗡 ¿Eso es una espada?", ROJO, "La espada",
      acc("Apoya la hoja en el suelo. La piedra cruje") + GU +
      "Dicen que no es una espada, que es un pedazo de muralla con mango. §cTienen razón.§r\n\n"
      "Por eso funciona. Lo que yo corto no está hecho de carne normal.\n\n"
      "§7El herrero que la forjó dijo que nadie podría levantarla. Le pagué el doble por equivocarse."),
     ("🩸 ¿Qué es esa marca en tu cuello?", MORADO, "La marca",
      acc("Se toca la marca. Está sangrando un poco, aunque no tiene ninguna herida") + GU +
      "Una marca de sacrificio. Me la grabaron unos que vendieron a sus compañeros a algo de más allá. A los míos.\n\n"
      "§5De noche, los muertos la huelen.§r Vienen a por mí. Cada noche.\n\n"
      "§7Por eso no duermo dentro del Gremio. No quiero que lo que me persigue os encuentre a vosotros."),
     ("🔥 ¿Qué buscas?", ORO, "Lo que busca",
      acc("Te mira por fin. Tiene un solo ojo bueno, y arde") + GU +
      "Busco a los que me traicionaron. Uno en concreto. El que fue mi amigo.\n\n"
      "No espero que el Dios Supremo me perdone por lo que voy a hacer cuando lo encuentre. §6Tampoco se lo he pedido.§r\n\n"
      "§7Si quieres consejo de alguien que ha sobrevivido a todo: no te ates a nadie que quiera llegar más alto que tú.")],
    "Que aguantes la noche, Guts.",
    acc("Se echa la espada al hombro") + GU +
    "Mi trabajo empieza cuando el sol se pone. Si quieres venir, hazte fuerte primero.\n\n"
    "§7Y trae antorchas. Muchas.",
    ["...", "§4Que vengan. Todos.", "La noche se acerca.", "*afila la espada en silencio*"])

# 12 ---------------- ARCHER EMIYA ----------------
AR = P_("c", "Archer")
npc(12, "5e694020-c03c-46ff-9073-fb08f0bf6c77", "Archer", AR, "minecraft:item.crossbow.shoot",
    acc("Un hombre de piel morena, pelo blanco y capa roja te observa con media sonrisa, los brazos cruzados") + AR +
    "Vaya. Otro aspirante a héroe. Déjame adivinar: quieres salvar a todo el mundo.\n\n§7Siéntate. Te ahorraré unos cuantos años de desengaño.",
    [("🏹 ¿Eres arquero o espadachín?", AZUL, "Proyectar armas",
      acc("Abre la mano vacía. Durante un parpadeo, aparece en ella una espada perfecta... y se deshace en polvo de luz") + AR +
      "Las dos cosas. Ninguna. Cualquier arma que haya visto una vez, §bpuedo copiarla§r. No es una espada de verdad, pero corta igual.\n\n"
      "Y si la disparo con el arco, mejor todavía.\n\n"
      "§7Los de la Torre dicen que es imposible. Les dejé una copia de su báculo mayor encima de la mesa. Dejaron de decirlo."),
     ("⚖ ¿Qué tiene de malo querer salvar a todos?", ROJO, "El ideal del héroe",
      acc("Se le borra la sonrisa") + AR +
      "Nada. Es un ideal precioso. Yo también lo tuve.\n\n"
      "§cEl problema es que para salvar a cien, a veces tienes que dejar caer a uno.§r Y luego a diez. Y un día te das cuenta de que llevas la cuenta de los que no salvaste, no de los que sí.\n\n"
      "§7Si te vas a hacer héroe, que sea por ti. No por un sueño que heredaste de otro."),
     ("🍳 Dicen que discutes con el chef", ORO, "La cocina",
      acc("Recupera la media sonrisa, esta vez sincera") + AR +
      "Querricus es un genio, no lo niego. Pero le echa demasiada salsa a todo. Un buen plato no esconde el ingrediente, §6lo respeta§r.\n\n"
      "Me deja usar los fogones los domingos. Quique dice que mi caldo es mejor que el suyo. Querricus aún no le ha perdonado.\n\n"
      "§7No se lo digas a nadie, pero cocinar es lo único que todavía hago por gusto.")],
    "Hasta luego, Archer.",
    acc("Suspira, como quien ya ha visto esto muchas veces") + AR +
    "Prefiero los encargos de vigilar desde lejos. Murallas, caminos, pasos de montaña. Desde arriba se ve todo.\n\n"
    "§7Cuando Edergart necesite un arco de confianza para alguna escolta, dile que me busque. Y tú, ven también. Alguien tiene que hacer de cebo.",
    ["Mi cuerpo está hecho de espadas.", "§c¿Salvar a todos? Qué ingenuo.", "Esta salsa necesita menos sal.", "*vigila el horizonte desde lejos*"])

for k, v in D.items():
    open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(D), min(D), max(D))
