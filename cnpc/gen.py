# -*- coding: utf-8 -*-
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
def js(s): return json.dumps(s, ensure_ascii=False)

GRIS=11184810; MORADO=11141290; ORO=16766720; ROJO=16733525; AZUL=5636095; BLANCO=14737632; VERDE=5635925

def opt(slot, title, dialog=-1, color=BLANCO, cmd=""):
    t = 1 if dialog >= 0 else 0
    return '{ "Option": { "OptionType": %d, "Title": %s, "Dialog": %d, "DialogCommand": %s, "DialogColor": %d }, "OptionSlot": %d }' % (t, js(title), dialog, js(cmd), color, slot)

def options(lst):
    return "[ " + ", ".join(opt(i, *o) for i, o in enumerate(lst)) + " ]"

def dialog(did, title, text, opts, quest=-1, sound="", avq=None, avd=None):
    # avq: lista de (tipo, questId) hasta 4 ; avd: lista de (tipo, dialogId) hasta 4
    avq = (avq or []) + [(0, -1)] * 4
    avd = (avd or []) + [(0, -1)] * 4
    qn = ["AvailabilityQuest", "AvailabilityQuest2", "AvailabilityQuest3", "AvailabilityQuest4"]
    dn = ["AvailabilityDialog", "AvailabilityDialog2", "AvailabilityDialog3", "AvailabilityDialog4"]
    f = []
    for i in range(4):
        f.append('"%s": %d, "%sId": %d' % (qn[i], avq[i][0], qn[i], avq[i][1]))
        f.append('"%s": %d, "%sId": %d' % (dn[i], avd[i][0], dn[i], avd[i][1]))
    return ('{ "DialogId": %d, "DialogTitle": %s, "DialogText": %s, "DialogQuest": %d, "DialogSound": %s, "DialogCommand": "", '
            '"DialogDisableEsc": 0b, "DialogShowWheel": 0b, "DialogHideNPC": 0b, %s, '
            '"AvailabilityScoreboardObjective": "", "AvailabilityScoreboardType": 0, "AvailabilityScoreboardValue": 0, '
            '"AvailabilityScoreboard2Objective": "", "AvailabilityScoreboard2Type": 0, "AvailabilityScoreboard2Value": 0, '
            '"AvailabilityFaction": 0, "AvailabilityFactionId": -1, "AvailabilityFactionStance": 0, '
            '"AvailabilityFaction2": 0, "AvailabilityFaction2Id": -1, "AvailabilityFaction2Stance": 0, '
            '"AvailabilityDayTime": 0, "AvailabilityMinPlayerLevel": 0, '
            '"OptionFactions1": 0, "OptionFactions2": 0, "OptionFaction1Points": 0, "OptionFaction2Points": 0, '
            '"DecreaseFaction1Points": 0b, "DecreaseFaction2Points": 0b, '
            '"DialogMail": { "Subject": "", "MailQuest": -1, "BeenRead": 0b, "MailItems": [ ], "Sender": "", "Message": { }, "Time": 0L, "TimePast": 0L }, '
            '"Options": %s, "ModRev": 18 }') % (did, js(title), js(text), quest, js(sound), ", ".join(f), options(opts))

AFTER, BEFORE, ACTIVE, CANSTART = 1, 2, 3, 6

# ---------- objetos ----------
def jtxt(t, color, bold=False, italic=False):
    return json.dumps({"text": t, "color": color, "bold": bold, "italic": italic}, ensure_ascii=False)

def item(slot, iid, count, tag=None):
    s = '{ "Slot": %db, "id": %s, "Count": %db' % (slot, js(iid), count)
    if tag: s += ', "tag": ' + tag
    return s + ' }'

def nbt_display(name, color, lore, bold=False):
    return '"display": { "Name": %s, "Lore": [ %s ] }' % (js(jtxt(name, color, bold)), ", ".join(js(jtxt(l, "gray", italic=True)) for l in lore))

def artefacto(key, name, color, lore, cmd=0):
    return '{ "sexyland": { "artefacto": %s }, %s, "Enchantments": [ { "id": "minecraft:unbreaking", "lvl": 1s } ], "HideFlags": 1 }' % (js(key), nbt_display(name, color, lore))

def book(title, author, pages, name, color, lore):
    pj = ", ".join(js(json.dumps(p, ensure_ascii=False)) for p in pages)
    return '{ "title": %s, "author": %s, "generation": 3, "resolved": 1b, "pages": [ %s ], %s, "Enchantments": [ { "id": "minecraft:unbreaking", "lvl": 1s } ], "HideFlags": 1 }' % (js(title), js(author), pj, nbt_display(name, color, lore, True))

def P(*parts):
    out = [""]
    for p in parts:
        if isinstance(p, str): out.append({"text": p, "color": "black"})
        else: out.append(p)
    return out
def H(t, c="dark_red"): return {"text": t + "\n\n", "color": c, "bold": True}
def I(t): return {"text": t, "color": "dark_gray", "italic": True}
def C(t, c, b=False): return {"text": t, "color": c, "bold": b}

FRAGMENTO = artefacto("sello_fracturado", "Fragmento de Sello Fracturado", "dark_purple",
                      ["Piedra negra, fría como una cripta.", "Un ojo sin párpado grabado en el canto.", "Llévalo al Arcano Cassian."])
MARCA = artefacto("marca_ojo", "Marca del Ojo", "dark_purple",
                  ["Pergamino profanado con un ojo sin párpado.", "Late cuando nadie lo mira.", "Llévalo a Aquel que Todo lo Ve."])

NOTA = book("Nota sin firma", "???", [
    P(I("(Papel áspero, doblado en cuatro. Huele a cera negra. En lugar de firma, un ojo dibujado sin párpado.)\n\n"),
      C("Al Sumo Sacerdote Mildr,\ny a quien sostenga esta nota en su lugar:", "dark_purple")),
    P("Habéis bajado a las criptas con cirios y salmos, buscando a quien deja estas notas. Habéis encontrado huesos. ",
      C("Yo os vi encender cada vela.", "dark_red")),
    P("Mildr cree que el pulso bajo la plaza es castigo. Thorne cree que es una fuga que puede medir. El Emperador cree que puede ordenarle callar. ",
      C("Los tres se equivocan", "dark_red", True), " del mismo modo: creen que les pertenece."),
    P("Mañana la Torre enviará a alguien a recoger lo que vuestra vigilia ha removido. Ya sé a quién. ",
      "Ya sé qué traerá. Y ya sé a quién se lo dará."),
    P(C("No estoy un paso por delante.\n\n", "dark_purple", True), "Estaba aquí antes de que pusierais la primera piedra.\n\n",
      I("Seguid rezando. El cerrojo bajo la plaza no escucha plegarias... pero yo sí.\n\n"), C("          👁", "dark_purple")),
], "Nota sin firma", "dark_purple", ["Escrita con tinta que no termina de secar.", "Firmada con un ojo sin párpado."])

NOTAS_FRACTURA = book("Notas sobre la Fractura", "Arcano Cassian", [
    P(H("NOTAS SOBRE LA\nFRACTURA DEL SELLO", "dark_aqua"), I("Registro privado del Arcano Cassian.\nNo apto para el archivo oficial de la Torre.")),
    P(C("I. ", "dark_aqua", True), "El fragmento no se desprendió por desgaste. Las fisuras siguen un patrón: ",
      C("alguien lo ha erosionado a propósito", "dark_red"), ", con paciencia, durante años."),
    P(C("II. ", "dark_aqua", True), "La obsidiana que llora en las ruinas responde al fragmento. Late cuando se acercan. ",
      "Es el mismo material del cerrojo bajo la plaza. El Sello fue forjado con lágrimas de algo que no era de este mundo."),
    P(C("III. ", "dark_aqua", True), "El ojo grabado en el canto no es una firma. Es una ",
      C("mirilla", "dark_purple", True), ". Quien lo grabó puede ver a través de él."),
    P(C("IV. ", "dark_aqua", True), "Si esto es cierto, todo lo que hemos hablado con el fragmento sobre la mesa ha sido escuchado.\n\n",
      I("Nota al margen: no informar al Gran Canciller hasta estar seguro. Si me equivoco, me tomarán por loco. Si acierto... ya es tarde.")),
], "Notas sobre la Fractura del Sello", "dark_aqua", ["Registro privado del Arcano Cassian.", "Habla del Sello bajo la plaza."])

ERROR_CIELO = book("El Error del Cielo", "???", [
    P(H("EL ERROR DE QUIENES\nCREEN ENCADENAR\nEL CIELO", "dark_purple"), I("Sin autor. Sin fecha.\nEl papel está caliente al tacto.")),
    P("El Cónclave Celestial no cayó por un enemigo. Cayó porque cada uno de sus miembros creyó ser el único que veía con claridad. ",
      C("El orgullo fue su grieta.", "dark_red")),
    P(C("La Torre ", "dark_aqua", True), "repite el error. Thorne mide el éter con astrolabios y cree que medir es dominar. Cuando la aguja tiemble, sus registros serán su epitafio."),
    P(C("La Catedral ", "gold", True), "repite el error. Mildr confunde obediencia con fe y fe con certeza. Sus cirios iluminan el altar... y dejan a oscuras la cripta."),
    P(C("La Corona ", "dark_red", True), "repite el error. Aldric gobierna sobre las cenizas de un orden que no entiende, y llama paz al silencio de quienes no se atreven a hablar."),
    P("Tú has bajado. Has tocado el cerrojo. Has visto lo que ellos no ven.\n\n", C("Ahora eres el único que no puede fingir que no sabe.\n\n", "dark_purple", True),
      I("Cuando el suelo vuelva a temblar, recuerda quién te avisó."), C("\n\n          👁", "dark_purple")),
], "El Error de Quienes Creen Encadenar el Cielo", "dark_purple", ["Un libro sin autor.", "Habla de la Torre, la Catedral y la Corona."])

def potion(name):
    return '{ "Potion": "minecraft:strong_regeneration", %s }' % nbt_display(name, "gold", ["Bendecida en la vigilia de Mildr.", "Sabe a cera y a hierro."])

ESPADA = '{ %s, "Enchantments": [ { "id": "minecraft:sharpness", "lvl": 4s }, { "id": "minecraft:unbreaking", "lvl": 3s }, { "id": "minecraft:smite", "lvl": 0s } ] }' % nbt_display("Hoja del Custodio del Sello", "dark_aqua", ["Forjada en la Torre para quien vigila el cerrojo.", "Vibra cerca de la obsidiana que llora."], True)
ESPADA = ESPADA.replace(', { "id": "minecraft:smite", "lvl": 0s }', '')
YELMO = '{ %s, "Enchantments": [ { "id": "minecraft:protection", "lvl": 4s }, { "id": "minecraft:unbreaking", "lvl": 3s }, { "id": "minecraft:respiration", "lvl": 3s } ] }' % nbt_display("Yelmo del Ojo sin Párpado", "dark_purple", ["Quien lo lleva nunca está del todo solo.", "Regalo de Aquel que Todo lo Ve."], True)

def quest(qid, title, qtype, text, complete_text, rewards, xp, completer="", completion=0, nextq=-1, items=None, kills=None, ignore_nbt=1):
    base = ('{ "Type": %d, "QuestCompletion": %d, "QuestCommand": "", '
            '"QuestFactionPoints": { "DecreaseFaction2Points": 0b, "OptionFaction2Points": 100, "OptionFaction1Points": 100, "OptionFactions2": -1, "OptionFactions1": -1, "DecreaseFaction1Points": 0b }, '
            '"Rewards": { "NpcMiscInv": [ %s ] }, "CompleterNpc": %s, "NextQuestId": %d, "CompleteText": %s, "Text": %s, '
            '"QuestMail": { "Subject": "", "MailQuest": -1, "BeenRead": 0b, "MailItems": [ ], "Sender": "", "Message": { }, "Time": 0L, "TimePast": 0L }, '
            '"RandomReward": 0b, "Title": %s, "QuestRepeat": 0, "RewardExp": %d, "ModRev": 18') % (
            qtype, completion, ", ".join(rewards), js(completer), nextq, js(complete_text), js(text), js(title), xp)
    if items is not None:
        base += ', "LeaveItems": 0b, "IgnoreNBT": %db, "IgnoreDamage": 0b, "Items": { "NpcMiscInv": [ %s ] }' % (ignore_nbt, ", ".join(items))
    if kills is not None:
        base += ', "QuestDialogs": [ %s ]' % ", ".join('{ "Value": %d, "Slot": %s }' % (n, js(m)) for m, n in kills)
    return base + " }"

S = "numismatic-overhaul:silver_coin"; G = "numismatic-overhaul:gold_coin"
Q = {}
D = {}

# ================= MILDR =================
MILDR = "§6§lSumo Sacerdote Mildr:§r "
D[9840] = dialog(9840, "Mildr: Las notas del Ojo",
    "§7§o(Mildr cierra un libro de salmos con más fuerza de la necesaria. Sobre el atril hay varias notas arrugadas, todas marcadas con el mismo dibujo: un ojo sin párpado)§r\n\n" + MILDR +
    "Los Centinelas las encuentran cada amanecer. Clavadas en la puerta de la Catedral, metidas entre los cirios, escritas con hollín en la base de la espada de la plaza. Nadie ve a quien las deja.\n\n"
    "Y por las noches, bajo el pavimento, algo late. Los fieles lo llaman castigo divino. Yo lo llamo lo que es: una herejía que se arrastra por nuestras criptas.",
    [("✝ Decidme qué necesitáis. Bajaré a las criptas.", 9841, ORO),
     ("¿Qué dicen exactamente esas notas?", 9842, BLANCO),
     ("Hablemos de la espada de la plaza.", 9112, BLANCO),
     ("« Volver", 9110, GRIS),
     ("Retirarse", -1, GRIS)], sound="minecraft:block.bell.resonate")
D[9841] = dialog(9841, "Mildr: La Vigilia de Cera Negra",
    "§7§o(Te mira largo rato, como si sopesara tu alma antes que tu espada)§r\n\n" + MILDR +
    "Las criptas bajo la ciudad llevan décadas selladas por orden del Emperador, pero los muertos no obedecen edictos. Algo los está despertando.\n\n"
    "Baja y purga lo que encuentres: §ezombis y esqueletos§r, diez de cada. Después tráeme §e6 velas§r y §e12 huesos§r de los caídos: los quemaremos en vigilia, y su ceniza sellará la entrada de nuevo.\n\n"
    "Y si encuentras otra de esas notas... no la leas en voz alta.\n\n§e§lMisión aceptada:§r La Vigilia de Cera Negra",
    [("Que el Dios Supremo me guarde.", -1, ORO)], quest=34, sound="minecraft:block.bell.use",
    avq=[(CANSTART, 34)])
D[9842] = dialog(9842, "Mildr: Lo que dicen las notas",
    "§7§o(Baja la voz. Por primera vez parece menos un sacerdote y más un hombre cansado)§r\n\n" + MILDR +
    "Hablan del §5Cónclave Celestial§r como si aún existiera. Dicen que la fe de esta Catedral se construyó sobre la tumba de algo que nunca murió del todo. Que el Dios Supremo no es heredero de nadie... sino carcelero.\n\n"
    "Blasfemia. Pura blasfemia. Y sin embargo, quien la escribe sabe cosas que solo están en los archivos sellados de esta casa. §7§oEso es lo que me quita el sueño.",
    [("« Volver", 9840, GRIS), ("Retirarse", -1, GRIS)], sound="minecraft:ambient.cave")

Q[34] = quest(34, "La Vigilia de Cera Negra I: La Purga", 2,
    "Mildr te ha pedido purgar las criptas bajo Valdoria. Abate a 10 zombis y 10 esqueletos de las profundidades.",
    "§7§o(Cuando cae el último esqueleto, el silencio de la cripta se vuelve tan espeso que oyes tu propio pulso... y otro, más lento, bajo la piedra)§r\n\n§6Purga completada.§r Recoge §e6 velas§r y §e12 huesos§r y llévaselos al Sumo Sacerdote Mildr, en la Catedral.",
    [item(0, S, 20)], 400, completion=1, nextq=35, kills=[("Zombie", 10), ("Skeleton", 10)])
Q[35] = quest(35, "La Vigilia de Cera Negra II: Los Cirios del Sello", 0,
    "Lleva al Sumo Sacerdote Mildr, en la Catedral, 6 velas y 12 huesos de los muertos que purgaste para la vigilia.",
    "§7§o(Mildr recibe las velas y los huesos con una oración murmurada. Al vaciar tu bolsa sobre el altar, algo cae entre los huesos: un papel doblado en cuatro. Lleva dibujado un ojo sin párpado. Mildr palidece)§r\n\n" + MILDR +
    "Esto no estaba aquí cuando bajaste. Lo sé. Lo sabes. Y él sabía que lo traerías hasta mi altar.\n\nToma tu paga y el agua de la vigilia. Y quédate esa nota: yo no pienso tocarla. Si la Torre pregunta... di que la Catedral cumplió con su deber.\n\n§6✦ Has recibido la Nota sin firma.",
    [item(0, G, 1), item(1, "minecraft:potion", 3, potion("Agua Bendita de la Vigilia")), item(2, "minecraft:written_book", 1, NOTA)], 600,
    completer="Mildr", completion=0, items=[item(0, "minecraft:candle", 6), item(1, "minecraft:bone", 12)], ignore_nbt=1)

# ================= PLÁCIDO =================
PLAC = "§e§lPlácido:§r "
D[9845] = dialog(9845, "Plácido: Los temblores",
    "§7§o(Plácido sonríe sin que la sonrisa le llegue a los ojos y se asegura de que ningún paje esté escuchando)§r\n\n" + PLAC +
    "¿Los temblores? En palacio nadie los menciona, lo cual quiere decir que todo el mundo habla de ellos.\n\n"
    "Los guardias de la plaza piden cambiar de turno; dicen que la espada §ozumba§r de noche. El Sumo Sacerdote ha mandado gente a las criptas sin consultar a la Cancillería. La Torre ha pedido los planos del alcantarillado... §olos planos del alcantarillado§r, querido amigo.\n\n"
    "Y esta mañana encontré una nota en mi propio escritorio. Un ojo sin párpado. En §omi§r escritorio. Cuando alguien entra en la Cancillería sin que yo me entere, no es un rumor: es un mensaje.",
    [("« Otra pregunta", 9610, GRIS), ("Mis labios están sellados, Plácido.", -1, GRIS)], sound="minecraft:block.wooden_door.close")

# ================= CASSIAN =================
CAS = "§b§lArcano Cassian:§r "
D[9850] = dialog(9850, "Cassian: Las lecturas bajo la ciudad",
    "§7§o(Pasa un dedo por un registro rúnico mientras la luz del candil parpadea de forma antinatural. Alza la vista hacia ti con gravedad contenida)§r\n\n" + CAS +
    "Las lecturas bajo la ciudad han vuelto a alterarse. No es una simple filtración de éter ni un descuido de hechiceros como Xoch. Hay un patrón deliberado... como si alguien estuviera probando la resistencia de lo que yace bajo Valdoria y dejando migas de pan para que nos mordamos entre nosotros.\n\n"
    "Y ahora la Catedral baja a las criptas sin avisarnos. Necesito pruebas reales antes de que esto se convierta en una guerra de sermones contra astrolabios.",
    [("¿Qué estás buscando exactamente ahí abajo, Cassian?", 9851, AZUL),
     ("✦ Dime qué necesito traer y limpiaré esa zona.", 9852, ORO),
     ("Suena a trampa. Volveré más adelante.", -1, GRIS)], sound="minecraft:block.enchantment_table.use", avq=[(AFTER, 35)])
D[9851] = dialog(9851, "Cassian: El Sello y el Cónclave",
    "§7§o(Baja la voz, asegurándose de que nadie más escuche en la sala)§r\n\n" + CAS +
    "Los libros de la Catedral hablan de gloria divina y los nobles de palacio fingen que el orden es eterno. Pero el §5Cónclave Celestial§r se quebró mucho antes de que se alzaran estas murallas, y parte de aquel conflicto quedó sellado bajo tierra.\n\n"
    "Quien se hace llamar §5Aquel que Todo lo Ve§r conoce esas grietas mejor que nosotros... y sabe que si la Corona, Mildr y el Gran Canciller entran en guerra abierta, nadie vigilará el cerrojo.",
    [("✦ Entendido. Dame los detalles de la misión.", 9852, ORO), ("Prefiero no meterme en eso todavía. Adiós.", -1, GRIS)])
D[9852] = dialog(9852, "Cassian: Los objetivos",
    "§7§o(Señala un punto en su mesa de trabajo con gesto firme)§r\n\n" + CAS +
    "Las fugas se concentran en las ruinas profundas y en las grietas donde la piedra se vuelve negra. Primero rompe su cerco: abate a §e6 endermans§r y §e6 esqueletos§r; los que merodean cerca de las fisuras arrastran el residuo.\n\n"
    "Luego tráeme §e3 bloques de obsidiana llorosa§r —la que gotea luz morada en los portales en ruinas— y el §5Fragmento de Sello Fracturado§r que encontrarás al romper el cerco.\n\n"
    "No vayas confiado: donde el sello pierde fuerza, la oscuridad se vuelve más densa... y más astuta.",
    [("✔ Acepto. Volveré con los fragmentos y el sello.", 9853, ORO), ("Debo preparar mi equipo primero.", -1, GRIS)], avq=[(CANSTART, 36)])
D[9853] = dialog(9853, "Cassian: El Pulso Bajo la Cera Negra",
    "§7§o(Cassian anota tu nombre en un registro aparte, uno que no guarda en el archivo oficial)§r\n\n" + CAS +
    "Si alguien de la Torre te pregunta, buscas setas para Xoch. Si alguien de la Catedral te pregunta... no te pregunta nadie de la Catedral. Ve.\n\n§e§lMisión aceptada:§r El Pulso Bajo la Cera Negra",
    [("Volveré con las pruebas.", -1, GRIS)], quest=36, sound="minecraft:block.respawn_anchor.charge", avq=[(CANSTART, 36)])
D[9854] = dialog(9854, "Cassian: El informe",
    "§7§o(Cassian no ha dormido. El fragmento descansa en una campana de cristal y, cada pocos segundos, el ojo grabado en su canto parece moverse)§r\n\n" + CAS +
    "He pasado la noche con él. Tengo que redactar el informe para el Gran Canciller y necesito saber qué vas a declarar tú. Lo que digas quedará en los registros de la Torre.",
    [("Entregaré el informe completo a La Alta Concordia.", 9855, AZUL),
     ("Hay que advertir que Aquel que Todo lo Ve nos manipula a todos.", 9856, MORADO),
     ("Necesito pensarlo.", -1, GRIS)], avq=[(AFTER, 37)], avd=[(BEFORE, 9855), (BEFORE, 9856)])
D[9855] = dialog(9855, "Cassian: Lealtad a la Torre",
    "§7§o(Asiente despacio y firma el informe sin mirarte)§r\n\n" + CAS +
    "La Torre te lo agradecerá. Thorne leerá esto esta noche y mañana tendrá un plan, porque siempre tiene un plan.\n\n"
    "§7§oCuando sales, oyes que Cassian vuelve a hablar, muy bajo, mirando el fragmento: «Espero que no estés escuchando».",
    [("Con permiso, Arcano.", -1, GRIS)])
D[9856] = dialog(9856, "Cassian: La advertencia",
    "§7§o(Cassian se queda inmóvil. Luego cubre la campana de cristal con un paño, como quien tapa la jaula de un pájaro)§r\n\n" + CAS +
    "Lo has dicho en voz alta delante de él. Ahora sabe que lo sabemos.\n\n"
    "Bien. Si la Torre, la Catedral y la Corona siguen sin hablarse, ganará él sin mover un dedo. Llevaré tu advertencia a Thorne... y una copia a Mildr. Que me expulsen si quieren.",
    [("Haced lo que debáis, Cassian.", -1, GRIS)])
D[9858] = dialog(9858, "Cassian: Las anomalías",
    "§7§o(Tiene los ojos enrojecidos y varios pergaminos esparcidos por el suelo)§r\n\n" + CAS +
    "Las lecturas del fragmento cambiaron de forma inexplicable la misma noche que tú desapareciste de la ciudad. Y los registros de la Torre... hay anotaciones con mi letra que yo no he escrito.\n\n"
    "No sé a quién has estado sirviendo estos días, y no voy a preguntarlo. Pero si vuelves a cruzarte con ese ojo, dile de mi parte que la Torre aún no ha dicho su última palabra.",
    [("« Otra pregunta", 9170, GRIS), ("Me marcho.", -1, GRIS)], avq=[(AFTER, 39)])

Q[36] = quest(36, "El Pulso Bajo la Cera Negra I: Reconocimiento", 2,
    "Cassian necesita romper el cerco alrededor de las fugas de éter. Abate a 6 endermans y 6 esqueletos cerca de las ruinas y grietas profundas.",
    "§7§o(Al caer el último, una piedra negra rueda hasta tus pies desde ninguna parte. En su canto hay un ojo grabado. Sabes, sin saber cómo, que antes no estaba ahí)§r\n\n§5Has encontrado el Fragmento de Sello Fracturado.§r Reúne §e3 obsidianas llorosas§r y llévaselo todo al Arcano Cassian, en la Torre.\n\n§6✦ Recompensa extra: +1 ranura de Curios de Collar.",
    [item(0, S, 20), item(1, "minecraft:paper", 1, FRAGMENTO)], 800, completion=1, nextq=37, kills=[("Enderman", 6), ("Skeleton", 6)])
Q[37] = quest(37, "El Pulso Bajo la Cera Negra II: Las Pruebas", 0,
    "Lleva al Arcano Cassian, en la Torre de La Alta Concordia, 3 obsidianas llorosas y el Fragmento de Sello Fracturado.",
    "§7§o(Examina el fragmento y la obsidiana con gesto sombrío, anotando algo en su cuaderno antes de mirarte)§r\n\n" + CAS +
    "Has vuelto... y con esto en la mano. Mira las marcas: no están hechas para destruir el sello de golpe, sino para debilitarlo mientras las facciones se desgastan arriba.\n\n"
    "Toma tu paga y este equipo. Guárdate bien lo que has visto; cuando los sellos ceden, los discursos de palacio y los sermones no detienen a nadie.\n\n"
    "§7Vuelve a hablar con Cassian cuando estés listo para decidir qué declararás en el informe.\n\n§6✦ Recompensa extra: +1 ranura de Curios de Anillo.",
    [item(0, G, 2), item(1, "minecraft:diamond_sword", 1, ESPADA), item(2, "minecraft:written_book", 1, NOTAS_FRACTURA)], 1500,
    completer="Arcano Cassian", completion=0, items=[item(0, "minecraft:crying_obsidian", 3), item(1, "minecraft:paper", 1, FRAGMENTO)], ignore_nbt=0)

# ================= AQUEL QUE TODO LO VE =================
OJO = "§5§lAquel que Todo lo Ve:§r "
D[9120] = dialog(9120, "Aquel que Todo lo Ve",
    "§7§o(Está entre dos columnas, donde la luz de los cirios no llega. No le has oído acercarse, pero él ya te estaba mirando cuando cruzaste la puerta)§r\n\n" + OJO +
    "Viniste. Bien. Mildr reza a tres pasos de aquí y no me ha visto en semanas. Eso debería decirte algo sobre la fe de esta casa.\n\n"
    "Valdoria está llena de ojos: los Centinelas vigilan tus manos, los sacerdotes tus palabras y la Torre tu sangre. Yo observo lo que todos ellos fingen no ver. ¿Te conformas con sus verdades cómodas... o quieres mirar bajo la superficie?",
    [("👁 Habla claro. ¿Qué es lo que nadie quiere ver en esta ciudad?", 9125, MORADO),
     ("¿Quién eres... de verdad?", 9127, MORADO),
     ("Háblame de la espada de la plaza.", 9122, BLANCO),
     ("¿Qué fue el Cónclave Celestial?", 9123, BLANCO),
     ("👁 Le entregué el fragmento a Cassian. ¿Qué quieres ahora?", 9870, ROJO),
     ("No me interesan los enigmas. Me retiro.", -1, GRIS)], sound="minecraft:ambient.cave")
D[9122] = dialog(9122, "Aquel que Todo lo Ve: La espada",
    "§7§o(Gira la cabeza hacia la plaza aunque entre vosotros hay muros de piedra)§r\n\n" + OJO +
    "Los sacerdotes te dirán que es el trofeo de la salvación. La Corona, que es un símbolo del Imperio. Ninguno te dirá la verdad: §ono es una espada, es un cerrojo§r.\n\n"
    "Se clavó para cerrar algo que cayó cuando el Cónclave se quebró. Acércate a medianoche y pon la mano en la piedra. Lo que late ahí abajo no es el corazón de la ciudad. Es lo que la ciudad tiene encerrado... y cada noche late un poco más fuerte.",
    [("« Otra pregunta", 9120, GRIS), ("Retirarse", -1, GRIS)], sound="minecraft:block.respawn_anchor.ambient")
D[9123] = dialog(9123, "Aquel que Todo lo Ve: El Cónclave",
    "§7§o(Durante un instante, su silueta parece demasiado alta para la nave de la Catedral)§r\n\n" + OJO +
    "Antes de que el mundo tuviera nombres, el §5Cónclave Celestial§r sostenía el firmamento. No eran dioses compasivos: eran arquitectos. Dictaban las leyes sobre las que descansa todo lo que existe.\n\n"
    "Discutieron sobre el destino de los hombres y el dominio del éter. La discusión se volvió guerra, y la guerra rasgó el cielo. Lo que cayó, lo sellaron bajo tierra con hierro y sacrificio.\n\n"
    "Yo estuve allí. Fui testigo. Y los testigos, viajero, son lo único que sobrevive a las guerras de los dioses.",
    [("« Otra pregunta", 9120, GRIS), ("Retirarse", -1, GRIS)], sound="minecraft:block.beacon.ambient")
D[9127] = dialog(9127, "Aquel que Todo lo Ve: Su identidad",
    "§7§o(Esboza una sombra de sonrisa inescrutable)§r\n\n" + OJO +
    "Los nombres son cadenas que los mortales usan para creer que comprenden aquello a lo que temen. Me llamaron de muchas formas cuando el Cónclave aún descendía a la tierra. Ahora basta con esto: §5Aquel que Todo lo Ve§r.\n\n"
    "Mientras Mildr reza, Thorne mide y Aldric firma edictos, alguien debe vigilar el cerrojo. No levanto ejércitos. No los necesito. Me basta con que cada uno desconfíe un poco más del otro... y con que tú sepas sobre qué suelo estás pisando.",
    [("Entiendo. Dime qué quieres que busque bajo la ciudad.", 9125, MORADO), ("Prefiero mantenerme al margen de tus juegos.", -1, GRIS)])
D[9870] = dialog(9870, "Aquel que Todo lo Ve: Tras el espejo",
    "§7§o(No se oye acercarse. Cuando giras la vista, ya está allí, observando la nave con una quietud antinatural)§r\n\n" + OJO +
    "Se lo entregaste a Cassian. Era previsible. Los hombres de la Torre siempre creen que poner una pieza sobre su mesa significa entender el tablero... pero no han visto lo que dejé grabado en ese fragmento.\n\n"
    "Has cruzado una línea al tocar lo que dormía bajo Valdoria. La pregunta ahora es si vas a seguir obedeciendo órdenes... o si vas a abrir los ojos.",
    [("¿Qué dejaste en ese fragmento y qué quieres de mí?", 9871, MORADO),
     ("Cassian y el Gran Canciller saben lo que hacen. No me venderé a una sombra.", 9872, AZUL),
     ("No tengo nada que hablar contigo.", -1, GRIS)], sound="minecraft:block.sculk_shrieker.shriek", avq=[(AFTER, 37)])
D[9871] = dialog(9871, "Aquel que Todo lo Ve: El encargo",
    "§7§o(Su tono no sube de volumen, pero pesa como una losa sobre la piedra)§r\n\n" + OJO +
    "Mientras Thorne discute en su torre y Mildr reza sobre cimientos huecos, el sello sigue perdiendo fuerza en las profundidades.\n\n"
    "Baja donde la corrupción es más densa y abate a §e5 endermans§r, §e5 creepers§r y §e5 arañas§r que merodean cerca de la fisura. Después tráeme §e3 fragmentos de eco§r de las ciudades antiguas de las profundidades, junto con la §5Marca del Ojo§r que encontrarás allí.\n\n"
    "Hazlo, y verás con tus propios ojos qué tan frágil es el orden que proteges.",
    [("✔ Lo haré, pero no por lealtad a ti. Quiero ver qué hay detrás.", 9873, ROJO), ("Aún no estoy listo para volver ahí abajo.", -1, GRIS)], avq=[(CANSTART, 38)])
D[9872] = dialog(9872, "Aquel que Todo lo Ve: El desafío",
    "§7§o(Una pausa breve y seca, como si midiera tu obstinación)§r\n\n" + OJO +
    "Ellos te usan mientras les sirves y te desechan cuando estorbas. El Cónclave Celestial cayó por orgullo y ceguera mucho antes de que Vaelen Thorne alzara un solo astrolabio.\n\n"
    "Si quieres seguir creyendo en sus muros, hazlo... pero no digas que no te advertí cuando el suelo vuelva a temblar.",
    [("Está bien. Dime qué necesitas que traiga.", 9871, MORADO), ("Guárdate tus advertencias.", -1, GRIS)])
D[9873] = dialog(9873, "Aquel que Todo lo Ve: La Mirada Tras el Espejo",
    "§7§o(Por primera vez, inclina la cabeza ante ti. No sabes si es respeto o burla)§r\n\n" + OJO +
    "No por lealtad. Por curiosidad. Es el mejor motivo que existe: fue el mismo que tuvo el Cónclave antes de caer.\n\n§e§lMisión aceptada:§r La Mirada Tras el Espejo",
    [("...", -1, GRIS)], quest=38, sound="minecraft:entity.warden.heartbeat", avq=[(CANSTART, 38)])

Q[38] = quest(38, "La Mirada Tras el Espejo I: La Fisura", 2,
    "Aquel que Todo lo Ve te exige una prueba. Abate a 5 endermans, 5 creepers y 5 arañas cerca de las zonas de corrupción profunda.",
    "§7§o(Cuando cae el último, encuentras a tus pies un pergamino ennegrecido, cálido como piel. En el centro, un ojo sin párpado se abre y te mira)§r\n\n§5Has encontrado la Marca del Ojo.§r Reúne §e3 fragmentos de eco§r y llévaselo todo a Aquel que Todo lo Ve, en la Catedral.",
    [item(0, S, 15), item(1, "minecraft:paper", 1, MARCA)], 1000, completion=1, nextq=39, kills=[("Enderman", 5), ("Creeper", 5), ("Spider", 5)])
Q[39] = quest(39, "La Mirada Tras el Espejo II: El Eco", 0,
    "Lleva a Aquel que Todo lo Ve, en la Catedral, 3 fragmentos de eco y la Marca del Ojo.",
    "§7§o(Toma las muestras sin prisa y asiente despacio. La Marca se deshace en ceniza entre sus dedos)§r\n\n" + OJO +
    "Lo has hecho. Ahora llevas en la piel el eco de lo que se agita bajo la ciudad. Toma tu recompensa y lee lo que he dejado escrito.\n\n"
    "Pronto la desconfianza entre la Corona, la Catedral y La Alta Concordia hará el resto de mi trabajo... y tú estarás justo en medio cuando estalle.",
    [item(0, G, 3), item(1, "minecraft:netherite_helmet", 1, YELMO), item(2, "minecraft:written_book", 1, ERROR_CIELO)], 2500,
    completer="Aquel que Todo lo Ve", completion=0, items=[item(0, "minecraft:echo_shard", 3), item(1, "minecraft:paper", 1, MARCA)], ignore_nbt=0)

# ---------- opciones nuevas para diálogos existentes ----------
PATCH = {
    "9110": options([("Pedir una bendición", 9111, BLANCO),
                     ("✝ Las notas del Ojo y los temblores", 9840, ORO),
                     ("Preguntar por las Túnicas Rojas", 9113, BLANCO),
                     ("Preguntar por el Siglo Vacío", 9114, BLANCO),
                     ("☁ Hablar del Portal del Cielo", 9760, ORO),
                     ("Retirarse", -1, GRIS)]),
    "9170": options([("Sí, quiero registrar mis aptitudes mágicas legalmente.", 9171, AZUL),
                     ("¿Qué sucede si un hechicero opera sin vuestra licencia?", 9173, AZUL),
                     ("✦ Las lecturas bajo la ciudad...", 9850, ORO),
                     ("✦ Sobre el informe del fragmento", 9854, MORADO),
                     ("Las anomalías de los registros", 9858, MORADO),
                     ("Solo pasaba a saludar. Me retiro.", -1, GRIS)]),
    "9610": options([("✦ La discreción tiene un precio, Plácido...", 9611, ORO),
                     ("¿Cómo están realmente las cosas en la corte?", 9613, BLANCO),
                     ("✦ Plácido, una palabra discreta...", 9616, ORO),
                     ("¿Qué se dice en palacio de los temblores?", 9845, MORADO),
                     ("No me meto en intrigas de nobles. Con permiso.", -1, GRIS)]),
}

os.makedirs(OUT + "/dialogs", exist_ok=True); os.makedirs(OUT + "/quests", exist_ok=True)
for k, v in D.items(): open(f"{OUT}/dialogs/{k}.json", "w", encoding="utf-8").write(v)
for k, v in Q.items(): open(f"{OUT}/quests/{k}.json", "w", encoding="utf-8").write(v)
json.dump(PATCH, open(OUT + "/patch_options.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({"nota": NOTA}, open(OUT + "/nota.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(D), "dialogos", len(Q), "misiones")
