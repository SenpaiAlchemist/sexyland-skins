# -*- coding: utf-8 -*-
# Aventureros del Gremio (IV): 7 protagonistas adaptados al lore de Eldoria (dialogos 10210-10251)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros4"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []
BASE = 10210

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

# 0 ---------------- KENSHIN ----------------
KE = P_("c", "Kenshin")
npc(0, "a8a38773-4480-4f08-9224-d2b4acc228ee", "kenshin_himura", "Kenshin Himura", "minecraft:entity.player.attack.sweep",
    acc("Un hombre menudo, de pelo rojo recogido y una cicatriz en forma de cruz en la mejilla, está barriendo el suelo del Gremio. Al verte, hace una reverencia exagerada") + KE +
    "Oh, buenos días, sí señor. Este humilde vagabundo solo está de paso, eso es. Si busca a alguien importante, se ha equivocado de persona, se ha equivocado.\n\n§7¿Puedo ayudarle en algo?",
    [("⚔ ¿Por qué llevas la espada al revés?", ROJO, "La espada invertida",
      acc("Desenvaina un palmo. El filo mira hacia él, no hacia ti") + KE +
      "Es una espada de filo invertido, eso es. Con ella puedo derribar a cualquiera... pero no matar a nadie.\n\n"
      "Hace muchos años juré que no volvería a quitar una vida. §cNi una más.§r\n\n"
      "§7Edergart dice que es una forma muy rara de ser aventurero. Este vagabundo opina que es la única forma de seguir siéndolo."),
     ("✝ ¿Y esa cicatriz en forma de cruz?", MORADO, "Battōsai",
      acc("Se toca la mejilla. Por un instante, sus ojos cambian de violeta a ámbar") + KE +
      "Antes de llegar a Eldoria, en otra guerra, en otra tierra, me llamaban §4Battōsai, el Destajador§r. Luché por un señor que prometía un mundo mejor. Corté a mucha gente para conseguirlo.\n\n"
      "Una de esas heridas me la hizo alguien que no se la merecía. §7La otra, alguien que intentaba protegerla.§r\n\n"
      "§7Por eso barro el suelo, sí señor. Hay manchas que no se van, pero uno lo sigue intentando."),
     ("🏰 ¿Qué piensas de la guerra de Eldoria?", ORO, "La guerra",
      acc("Deja la escoba apoyada en la pared con mucho cuidado") + KE +
      "Este vagabundo ha visto cómo empiezan las guerras: siempre con alguien que promete que será la última.\n\n"
      "El Emperador Aldric parece un hombre justo. Las tres casas, no tanto. §cY a los soldados nadie les pregunta nada.§r\n\n"
      "§7Si alguna vez hay que proteger a la gente de Valdoria, aquí estaré. Con la espada al revés, eso sí.")],
    "Cuídese mucho, sí señor.",
    acc("Sonríe con timidez") + KE +
    "¿Un encargo? Este humilde vagabundo solo acepta trabajos en los que nadie tenga que morir, eso es. Si alguien de Valdoria necesita protección, avíseme. §7Y si necesita que le barran el patio, también.",
    ["§7Oro... (。>﹏<。)", "*barre el suelo con muchísimo cuidado*", "Este humilde vagabundo no es nadie importante, eso es.", "§cNo volveré a matar. Nunca."])

# 1 ---------------- YATO ----------------
YA = P_("b", "Yato")
npc(1, "bc73033d-f8ea-40dc-9d4c-b9ded7dd98c9", "yato", "Yato", "minecraft:block.bell.use",
    acc("Un joven de chándal y bufanda está pegando carteles escritos a mano por toda la pared del Gremio. En todos pone lo mismo: «¡DIOS DELIVERY! Lo que necesites, por 5 monedas»") + YA +
    "¡Hola, cliente! ¿Tienes un problema? ¿Un gato perdido? ¿Un ex que no te deja en paz? ¡Yato lo soluciona todo por solo §e5 monedas§r!\n\n§7...Sí, de cobre. ¿Te parece mucho?",
    [("⛩ ¿Eres... un dios?", AZUL, "Un dios sin templo",
      acc("Saca pecho, orgulloso") + YA +
      "¡Por supuesto! Soy un dios de verdad, con poderes de verdad. Lo que pasa es que en Eldoria ya tenéis al §6Dios Supremo§r, y yo... bueno, aún no tengo templo.\n\n"
      "§7Ni seguidores. Ni altar. Ni una mísera capillita.§r\n\n"
      "Pero cuando tenga un millón de fieles, ¡me construiré el templo más grande de Valdoria! §7El Sumo Sacerdote Mildr dice que eso es «herejía». Yo digo que es «emprendimiento»."),
     ("🗡 ¿Y tu arma?", MORADO, "Sekki",
      acc("Se pone serio. Por primera vez, la sonrisa desaparece") + YA +
      "Antes de ser dios de los recados, fui otra cosa. §5Dios de la calamidad.§r Me invocaban para matar. Y yo lo hacía.\n\n"
      "Mi arma es un espíritu que me acompaña. Si yo me ensucio las manos, §fella sufre§r. Así que he decidido no volver a hacerlo.\n\n"
      "§7Bueno, casi nunca. Los monstruos de las mazmorras no cuentan. Creo."),
     ("🔔 ¿Cómo se te invoca?", ORO, "La invocación",
      acc("Te tiende un papel arrugado con un número escrito") + YA +
      "Muy fácil: escribes mi nombre en cualquier pared y dejas una moneda. §e¡Y aparezco!§r\n\n"
      "Ojo, no vale con pensarlo fuerte. Tiene que ser por escrito. Y con moneda. §7Sin moneda no hay milagro, que esto no es una ONG.\n\n"
      "§7Si me ves rezando en la catedral... no es lo que parece. Estoy viendo cómo lo hace la competencia.")],
    "¡Recuérdame en tus oraciones!",
    acc("Se frota las manos") + YA +
    "¿Un encargo? ¡Para eso estoy! Lo que sea: buscar, encontrar, perseguir, espantar... §e5 monedas por adelantado§r. §7Y si me recomiendas a tus amigos, te hago descuento de fiel.",
    ["§e¡DIOS DELIVERY! ¡5 monedas!", "*pega otro cartel en la pared*", "§7Un millón de fieles... solo me faltan novecientos noventa y nueve mil...", "¡Soy un dios de verdad, que conste!"])

# 2 ---------------- KAKASHI ----------------
KA = P_("7", "Kakashi")
npc(2, "6a7e3a93-cba6-4e62-abdc-15499fdb192b", "kakashi_hatake", "Kakashi Hatake", "minecraft:item.book.page_turn",
    acc("Un hombre de pelo plateado, con la cara tapada por una máscara y un ojo cubierto, lee un libro de tapas naranjas apoyado en una columna. No levanta la vista") + KA +
    "Yo. Perdona el retraso. Me perdí en el camino de la vida.\n\n§7¿Querías algo?",
    [("📕 ¿Qué estás leyendo?", ORO, "El libro naranja",
      acc("Cierra el libro con un dedo dentro, para no perder la página") + KA +
      "Literatura de alto nivel. §7Muy alto. No apta para menores.§r\n\n"
      "Lo encontré en la biblioteca de Valdoria, en una estantería que nadie mira. Desde entonces lo releo. Cuarta vez.\n\n"
      "§7Si el Sumo Sacerdote pregunta, es un libro de oraciones."),
     ("👁 ¿Por qué te tapas el ojo?", ROJO, "El ojo prestado",
      acc("Se levanta un poco la banda. El ojo de debajo es rojo, con tres marcas negras girando") + KA +
      "No es mío. Me lo dio un amigo cuando creíamos que se iba a morir. §cEse ojo lo copia todo§r: cualquier técnica que vea, puedo repetirla.\n\n"
      "El problema es que el amigo no se murió. §7Está aquí mismo, en el Gremio. Lleva una máscara naranja y finge no conocerme.§r\n\n"
      "§7Tenemos una conversación pendiente. Llevamos años posponiéndola."),
     ("⚡ ¿Sabes luchar o solo leer?", AZUL, "Mil técnicas",
      acc("Sin moverse, de repente está detrás de ti. Y luego otra vez en la columna") + KA +
      "Un poco de las dos cosas. Me llaman §bel ninja que copia mil técnicas§r. Lo de mil es una exageración. Son unas novecientas.\n\n"
      "Y hay una que es solo mía: concentro un rayo en la mano y atravieso lo que haya delante. Suena como mil pájaros.\n\n"
      "§7Pero prefiero no usarla. Es cansado. Y me hace perder la página.")],
    "Nos vemos. Llegaré tarde, seguro.",
    acc("Vuelve a abrir el libro") + KA +
    "¿Un encargo? Lo tendré en cuenta. Mañana. O pasado. §7Si es urgente, busca a otro... y si nadie puede, ven a buscarme. Esa parte siempre la cumplo.",
    ["§7Yo.", "*pasa una página de su libro naranja*", "Perdón, había un gato negro en el camino.", "§7Quien abandona a sus compañeros es peor que basura."])

# 3 ---------------- RIMURU ----------------
RI = P_("b", "Rimuru")
npc(3, "050e7302-5e13-43a3-94af-b7d091d8f063", "rimuru_tempest", "Rimuru Tempest", "minecraft:entity.slime.squish_small",
    acc("Un joven de pelo azul claro y aspecto amable te saluda con la mano. Por un instante juras que su brazo ha rebotado como si fuera de gelatina") + RI +
    "¡Hola! Encantado. Soy Rimuru. Aventurero, más o menos. Y antes de que preguntes: §bsí, soy un slime§r. Pero uno bastante majo.\n\n§7¿En qué te puedo ayudar?",
    [("🟦 ¿Un slime? ¿En serio?", AZUL, "El slime",
      acc("Se encoge de hombros y, durante un segundo, se convierte en una bola azul que bota en el suelo. Luego vuelve a ser humano") + RI +
      "En otra vida era un oficinista normal y corriente. Me apuñalaron por la calle, cerré los ojos... §by me desperté en una cueva siendo una bola de gelatina.§r\n\n"
      "Desde entonces puedo §fdevorar§r casi cualquier cosa y aprender lo que sabía.\n\n"
      "§7Los slimes de las cuevas de Eldoria me miran raro. Creo que les doy envidia."),
     ("🏙 ¿Qué haces en el Gremio?", VERDE, "Fundar una ciudad",
      acc("Sus ojos brillan de ilusión") + RI +
      "Allí de donde vengo fundé una ciudad donde monstruos y humanos vivían juntos. §aGoblins, lobos, ogros... todos trabajando codo con codo.§r\n\n"
      "He venido a Eldoria a aprender. Valdoria funciona, el Gremio funciona... §7y aquí hay muchos monstruos que nadie se ha parado a escuchar.§r\n\n"
      "§7A lo mejor algún día el Emperador acepta una embajada de goblins. Soy optimista."),
     ("🧠 Dicen que hablas solo", MORADO, "La Gran Sabia",
      acc("Se ríe, un poco avergonzado") + RI +
      "No hablo solo. Hablo con §5la Gran Sabia§r, una voz en mi cabeza que lo analiza todo: magias, venenos, mapas, recetas...\n\n"
      "Es muy útil. Aunque a veces me corrige delante de la gente y queda raro.\n\n"
      "§7Me ha dicho que tienes cara de buena persona. ...Y que llevas mal atadas las botas.")],
    "¡Hasta luego! Y no tengas miedo de los slimes.",
    acc("Rebota un poco sobre los talones") + RI +
    "¿Un encargo? Ahora mismo estoy estudiando qué monstruos de Eldoria son peligrosos de verdad y cuáles solo tienen mala fama. §7Si encuentras algún monstruo que no ataque, avísame. Me gustaría hablar con él.",
    ["§b¡No soy un slime malo!", "*rebota ligeramente sobre los talones*", "§7Gran Sabia, ¿eso se puede comer?", "Monstruos y humanos pueden vivir juntos."])

# 4 ---------------- GINTOKI ----------------
GI = P_("f", "Gintoki")
npc(4, "9ca4f9a6-80ff-467b-8ffe-1b757e6582dc", "gintoki_sakata", "Gintoki Sakata", "minecraft:entity.generic.drink",
    acc("Un hombre de pelo plateado y rizado, con un kimono mal puesto y una espada de madera en el cinto, está tirado en un banco bebiendo leche de fresa. Tiene cara de no haber dormido en tres días") + GI +
    "¿Qué quieres? Si vienes a cobrarme el alquiler, no estoy. Si vienes con trabajo... §ftampoco estoy, pero dime cuánto pagas.§r\n\n§7¿Y bien?",
    [("🍓 ¿Qué estás bebiendo?", ROJO, "Leche de fresa",
      acc("Levanta la botella como si brindara") + GI +
      "Leche de fresa. §cEl néctar de los dioses.§r El Sumo Sacerdote dirá que es vino de misa. Mentira. Esto es mejor.\n\n"
      "El médico de Valdoria me ha dicho que tengo el azúcar en la sangre por las nubes y que debería dejar los dulces.\n\n"
      "§7Le he dicho que debería dejar de ser médico. Estamos empatados."),
     ("🗡 ¿Una espada de madera?", ORO, "El samurái",
      acc("Da un par de golpecitos al mango. Pone «Tōya» grabado a cuchillo") + GI +
      "Me la compré en un mercadillo. Corta igual que una de verdad si sabes usarla. §7Y yo sé usarla.§r\n\n"
      "Antes de esto luché en una guerra contra invasores que venían de las estrellas. Perdimos. Mis compañeros se fueron cada uno por su lado.\n\n"
      "§7Ahora hago chapuzas: encontrar perros perdidos, arreglar tejados, darle una paliza a algún noble que se pasa de listo... Lo normal."),
     ("💸 ¿Por qué estás en el Gremio?", AZUL, "Yorozuya",
      acc("Se rasca la cabeza, avergonzado") + GI +
      "Porque debo tres meses de alquiler y la casera tiene peor genio que un dragón de Ice and Fire.\n\n"
      "Edergart me deja quedarme a cambio de hacer los encargos que nadie quiere. §fYorozuya Gin-chan: hacemos de todo§r. Bueno, de casi todo.\n\n"
      "§7Pero que conste: si alguien de este Gremio está en peligro de verdad, me levanto del banco. Eso no se cobra.")],
    "Ya, ya, adiós. Y tráeme leche de fresa la próxima vez.",
    acc("Se incorpora a medias, con pereza") + GI +
    "¿Un encargo? Vale, pero cobro por adelantado. En monedas o en dulces. §7Si es para salvar a alguien, gratis. Pero no se lo digas a nadie, que tengo una reputación que mantener.",
    ["§f¿Leche de fresa? ¿Alguien tiene leche de fresa?", "*se rasca la cabeza con cara de sueño*", "§7Tres meses de alquiler... la casera me va a matar.", "Mi alma es la que no se dobla."])

# 5 ---------------- OBITO ----------------
OB = P_("6", "Obito")
npc(5, "a23b12ca-8734-4274-8c0d-3ce20cb9721e", "obito_uchiha", "Obito Uchiha", "minecraft:entity.enderman.teleport",
    acc("Un hombre con una máscara naranja en espiral y un solo agujero para el ojo está apoyado en una esquina oscura del Gremio. No estabas seguro de que hubiera alguien ahí hasta que habla") + OB +
    "...No te acerques tanto. No me gusta la gente que mira directamente a la máscara.\n\n§7¿Qué quieres?",
    [("🌀 ¿Quién hay detrás de la máscara?", MORADO, "Nadie",
      acc("Ladea la cabeza") + OB +
      "Nadie. §5Eso es lo que soy.§r Hubo un chico que soñaba con ser jefe de su aldea y proteger a todos. Lo aplastó una roca.\n\n"
      "Lo que salió de debajo de esa roca... ya no tenía sueños. Solo un ojo que puede abrir puertas a otros sitios.\n\n"
      "§7Así llegué a Eldoria. Abrí una puerta al azar. Fue la primera cosa en años que no planeé."),
     ("👁 Kakashi dice que os conocéis", ROJO, "Kakashi",
      acc("La mano se le cierra en un puño. Tarda un rato en responder") + OB +
      "Kakashi lleva mi ojo. §cSe lo di para que protegiera a alguien que los dos queríamos. No lo consiguió.§r\n\n"
      "Durante mucho tiempo le odié por eso. Luego odié al mundo entero. Hice cosas que... §7no tienen perdón, ni aquí ni en ningún reino.§r\n\n"
      "§7Ahora le veo leer ese estúpido libro naranja y llegar tarde a todo. Y a veces, solo a veces, me dan ganas de quitarme la máscara y llegar tarde con él."),
     ("⛪ ¿Has pensado en confesarte?", ORO, "El perdón",
      acc("Suelta una risa seca") + OB +
      "¿Con el Sumo Sacerdote Mildr? Si le contara la mitad de lo que he hecho, la catedral se vendría abajo.\n\n"
      "Pero dicen que en Eldoria el §6Dios Supremo§r escucha a cualquiera que entre por la puerta. Incluso a los que entraron por otra puerta, como yo.\n\n"
      "§7...No me mires así. No he dicho que vaya a ir. He dicho que lo he pensado.")],
    "Vete. Y no le digas a Kakashi que he hablado contigo.",
    acc("Por el agujero de la máscara, el ojo rojo gira despacio") + OB +
    "¿Un encargo? Puedo llegar a cualquier sitio en un parpadeo. Pero no trabajo para nadie. §7...Si el Gremio necesita algo imposible, que me lo pida Edergart en persona. Puede que diga que sí.",
    ["§7...", "*desaparece un segundo en un remolino y vuelve a aparecer*", "§5En este mundo, donde hay luz, hay sombra.", "§7Ese libro naranja... qué asco."])

# 6 ---------------- ZORO ----------------
ZO = P_("a", "Zoro")
npc(6, "979206ec-d2a1-4c46-aaea-f01ed0eed5f9", "roronoa_zoro", "Roronoa Zoro", "minecraft:entity.player.attack.strong",
    acc("Un hombre de pelo verde, con tres espadas en el cinto y una cicatriz sobre el ojo izquierdo, está levantando una pesa enorme con una mano mientras duerme. O eso parece") + ZO +
    "...¿Mm? ¿Qué pasa? Estaba entrenando.\n\n§7No, no estaba dormido. ¿Qué quieres?",
    [("⚔ ¿Tres espadas?", VERDE, "Santōryū",
      acc("Se lleva la mano a la tercera espada y la muerde por el mango, sin desenvainar") + ZO +
      "Una en cada mano y otra en la boca. §aSantōryū, el estilo de las tres espadas.§r\n\n"
      "La blanca era de una amiga de la infancia. Le prometí que sería el mejor espadachín del mundo. Ella no llegó a verlo.\n\n"
      "§7Así que tengo que conseguirlo por los dos. Si en Eldoria hay alguien más fuerte que yo con la espada, dile que lo estoy buscando."),
     ("🧭 ¿Cómo llegaste a Valdoria?", ORO, "El sentido de la orientación",
      acc("Frunce el ceño, ofendido") + ZO +
      "Iba al puerto. Estaba §fjusto ahí delante§r. Giré a la izquierda y aparecí en otro continente.\n\n"
      "No me he perdido. §7Es el camino el que se ha movido.§r\n\n"
      "§7Ayer fui a por agua al pozo del patio y acabé en la catedral. El Sumo Sacerdote me bendijo dos veces porque pensó que había venido a confesarme."),
     ("💤 ¿Siempre duermes en el Gremio?", AZUL, "Entrenar y dormir",
      acc("Bosteza sin disimulo") + ZO +
      "Entrenar, dormir, beber. Por ese orden. A veces al revés.\n\n"
      "He oído que Meliodas sirve cerveza aquí al lado. Es mala, pero es gratis. §7Bueno, me la cobra a mí, pero no la pago.§r\n\n"
      "§7Si me ves dormido y vienen monstruos, no me despiertes. Me despierto solo.")],
    "Ya. Hasta luego.",
    acc("Se cuelga las tres espadas con un gesto rápido") + ZO +
    "¿Un encargo? Si hay que cortar algo grande, voy. §7Pero que alguien me acompañe y me diga por dónde se va. No porque me pierda. Es por... compañía.",
    ["§a¿Dónde está la salida? ...Vale, ya la encuentro yo.", "*duerme de pie con los brazos cruzados*", "§7Nada ha pasado.", "Seré el mejor espadachín del mundo."])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(D), min(D), max(D))
