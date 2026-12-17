// SexyLand - Biblioteca del Gremio (planta baja): llena las 30 estanterias talladas (x 681-690, y 89-91, z 213)
// con libros de lore del Gremio, expedientes de cada aventurero NPC (generados de sus dialogos) y de los jugadores.
// Se ejecuta una vez desde un NPC (evento tick) y deja un informe en sl_probe_x.txt.

var SL_X0 = 681, SL_X1 = 690, SL_Y0 = 89, SL_Y1 = 91, SL_Z = 213;

// ---------------- libros escritos a mano ----------------
var LORE = [
 { t: "Crónica del Gremio", a: "Edergart, Secretario", p: [
  "§3§lCRÓNICA DEL\nGREMIO DE\nAVENTUREROS\n\n§8de Valdoria\n\n§7Copia para la biblioteca de la planta baja. No se presta. No se arranca. No se pregunta.",
  "Antes del Gremio, los caminos de Eldoria eran de quien pudiera pagarlos. Mercenarios sin bandera cobraban por proteger y cobraban otra vez por no atacar.\n\nEl Gremio nació para poner precio justo a la espada.",
  "Su primera ley fue sencilla: §0todo contrato se escribe§r. Lo que no está en el registro no existe. Lo que está, se cumple.\n\nPor eso el Gremio tiene secretario antes que tesorero.",
  "El Gremio no sirve a la Corona, ni a la Catedral, ni a la Torre. Sirve al camino.\n\nEsa neutralidad le ha costado enemigos en las tres casas, y ninguno ha conseguido todavía cerrar sus puertas.",
  "Al frente está el §6Gran Maestre Arven Goldwyn§r, primer nombre del registro y único que puede recomendar a un afiliado para el rango de Aventurero.\n\nPor debajo, el secretario lleva las cuentas. Todas.",
  "Los veteranos como §2Cynan§r enseñan a los nuevos lo que no viene en ningún reglamento: cuándo huir, cuándo cobrar por adelantado y cuándo no hacer preguntas.",
  "§7Nota al margen, con otra letra:\n\n§8«Hay salas en este edificio que no figuran en los planos. Si las encuentras, no las apuntes aquí.»"]},
 { t: "Reglamento del Gremio", a: "Gran Maestre Arven Goldwyn", p: [
  "§3§lREGLAMENTO\nDEL GREMIO\n\n§8Por orden del Gran Maestre Arven Goldwyn.\n\n§7Quien lo ignore, que no se queje.",
  "§lI. La prueba.§r\nTodo aspirante debe superar la prueba de Edergart: seis criaturas abatidas y cuatro trofeos de caza.\n\nQuien no vuelve, no firma.",
  "§lII. La afiliación.§r\nSuperada la prueba, el aspirante paga §61 moneda de oro§r y recibe su §6ficha de Afiliado§r, con número único en el registro.",
  "§lIII. El ascenso.§r\nUn Afiliado sólo llega a §2Aventurero§r con la carta de recomendación del Gran Maestre y una cuota de §65 monedas de oro§r.",
  "§lIV. Los contratos.§r\nCada contrato se cumple una sola vez por cabeza. El Gremio no paga dos veces el mismo trabajo, ni perdona el que se abandona.",
  "§lV. Las instalaciones.§r\nPor edicto del Gran Maestre, sólo los Aventureros acreditados pueden usar las instalaciones del Gremio.\n\nQuien ayude a colarse a otro perderá su título y será exiliado.",
  "§lVI. Las Arcas.§r\nNadie toca la puerta de las Arcas. Nadie.\n\n§7La guardiana Elmira Herrero tiene permiso para recordarlo como considere oportuno.",
  "§lVII. La entrega.§r\nLas pruebas de un contrato se entregan en mano, §0en el inventario y no en la mochila§r. El secretario no rebusca en bolsas ajenas."]},
 { t: "La Escala de los Diez Rangos", a: "Edergart, Secretario", p: [
  "§3§lLA ESCALA DE\nLOS DIEZ RANGOS\n\n§7Ser Aventurero no te hace nadie. Te hace Recluta.",
  "§81.§r Aspirante\n§82.§r Recluta de Camino\n§83.§r Hoja Rasgada\n§84.§r Caminante de Frontera\n§85.§r Rastreador de Ruinas\n§86.§r Veterano de Ruta\n§87.§r Guardia de Contratos",
  "§58.§r §5Azote de la Brecha§r\n§69.§r §6Capitán de Vanguardia§r\n§610.§r §6§lCampeón del Gremio§r\n\n§7Por encima sólo está el Gran Maestre, y ese puesto no se pide en ningún mostrador.",
  "Se sube con §0contratos cumplidos§r: los que reparten los aventureros con estrella sobre la cabeza y los del tablón del secretario.\n\nLas misiones de otras casas no cuentan aquí.",
  "Cada rango exige su cuota en oro. Del cuarto al séptimo, además, pruebas de campo que el secretario examina una a una.",
  "Los tres últimos rangos exigen una prueba de un veterano:\n\n§4Guts§r para el Azote.\n§6Meliodas§r para el Capitán.\n§bSatoru Gojō§r para el Campeón.\n\n§7Ninguna se ha superado sin cicatrices.",
  "§7Al margen:\n\n§8«Guts no da la prueba del Azote y se calla. Siempre deja algo más. Un acertijo, dicen. Yo no lo he leído.»"]},
 { t: "Las Arcas del Gremio", a: "Anónimo", p: [
  "§6§lLAS ARCAS\nDEL GREMIO\n\n§7Lo que se sabe y lo que se dice.",
  "Tras la puerta de netherita de la planta baja duermen las Arcas: la caja del Gremio, las cuotas de cada afiliado y cosas que el secretario no apunta en el registro público.",
  "La custodia §cElmira Herrero§r, Guardia del Gremio. No duerme. No negocia. Avisa una vez.\n\nA la segunda, pega. A la tercera, pega más fuerte.",
  "Dicen que la llave sólo la tiene el Gran Maestre. Dicen también que la Corona no baja a las Arcas a cambio de algo que el Gremio le da cada luna.\n\n§7Nadie lo ha confirmado. Nadie lo ha desmentido.",
  "§8«Las Arcas no duermen. Yo tampoco.»\n\n§7— Elmira Herrero"]},
 { t: "La Guardia del Gremio", a: "Edergart, Secretario", p: [
  "§3§lLA GUARDIA\nDEL GREMIO\n\n§7Quién vigila a los que vigilan los caminos.",
  "§6Adrián Esguero§r guarda la puerta de la Zona de Aventureros. Sólo pasa quien lleva la acreditación del Gremio. Ha rechazado a nobles, a sacerdotes y a un sobrino del Canciller.",
  "§6Elmira Herrero§r custodia las Arcas. Su fuerza no está escrita en ningún registro porque nadie se ha atrevido a medirla.",
  "§6Neos§r y §6Tes§r guardan las cocinas y los pasillos bajos. Callados, puntuales, imposibles de sobornar.\n\n§7Lo sé porque lo intenté. Era una prueba. Más o menos.",
  "§6Zion§r gestiona el inventario del Gremio. Si falta un cofre, lo sabe. Si sobra, también."]},
 { t: "La Cocina del Gremio", a: "Querricus Estufadus", p: [
  "§6§lLA COCINA\nDEL GREMIO\n\n§7Porque nadie mata un troll con el estómago vacío.",
  "§6Gigi Diamond§r manda en los fogones. Si tu plato vuelve lleno, ella se entera. Si vuelve vacío, también, y sonríe.",
  "§6Quique Dacosta§r vende comida elaborada a precio razonable. Raciones para el camino, guisos que aguantan tres días y pan que no se rompe al primer golpe.",
  "Yo, §6Querricus Estufadus§r, no vendo nada. Cocino. Quien quiera probarlo, que se siente y espere.\n\n§7La paciencia también es un ingrediente."]},
 { t: "Manual del Recluta", a: "Cynan", p: [
  "§2§lMANUAL DEL\nRECLUTA\n\n§7Lo que Cynan le dice a todo el que llega, y casi nadie escucha.",
  "§l1.§r Busca la §6estrella dorada§r sobre la cabeza de un aventurero. Si la tiene, tiene trabajo para ti.",
  "§l2.§r Las pruebas de un contrato van §0en el inventario, no en la mochila§r. La mochila con recogida automática se las traga. Sácalas antes de hablar con quien te pagó.",
  "§l3.§r El tablón de Edergart tiene encargos para cada rango. Empieza por las alcantarillas. Todos empezamos por las alcantarillas.",
  "§l4.§r Si un guardia te avisa, no lo hace dos veces. Y no toques las Arcas.",
  "§l5.§r Si vas a Valoria, lleva viales de limpieza y comida de allí. La de aquí se pudre al cruzar.",
  "§l6.§r Vuelve vivo. Un muerto no cobra.\n\n§7— Cynan"]}
];

var JUGADORES = [
 { t: "Expediente: Arven Goldwyn", a: "Edergart, Secretario", p: [
  "§3§lEXPEDIENTE\nDEL GREMIO\n\n§6§lArven Goldwyn\n§8Gran Maestre\n\n§7Ficha GAV-AV-0001 · Primer nombre del registro.",
  "Fue el primero en firmar. Afiliado número uno, Aventurero número uno y, desde entonces, Gran Maestre del Gremio de Valdoria.",
  "Sólo él puede recomendar a un Afiliado para el rango de Aventurero. Sólo él tiene la llave de las Arcas. Sólo él sabe todo lo que hay bajo este edificio.",
  "Dictó el edicto que cierra las instalaciones a quien no lleve acreditación.\n\n§7Nunca lo he visto dudar. Lo he visto callar, que no es lo mismo."]},
 { t: "Expediente: Valha Holheart", a: "Edergart, Secretario", p: [
  "§3§lEXPEDIENTE\nDEL GREMIO\n\n§a§lValha Holheart\n§8Aventurera\n\n§7Ficha GAV-AV-0002.",
  "Segunda en el registro de Aventureros. Llegó, superó la prueba y pagó la cuota el mismo día, como quien ya sabía lo que venía a buscar.",
  "Sus contratos llegan siempre completos y con pruebas de sobra. Edergart no ha tenido que reclamarle nada.\n\n§7Eso, en este mostrador, es casi una leyenda."]},
 { t: "Expediente: SirCalus", a: "Edergart, Secretario", p: [
  "§3§lEXPEDIENTE\nDEL GREMIO\n\n§e§lSirCalus\n§8Aventurero · Caminante de Frontera\n\n§7Ficha GAV-AV-0003-Z.",
  "Venció a quien llevaba el título de La Mano y pasó a ser la Mano Derecha del Emperador. Aun así, firmó como Aventurero en este mostrador, como cualquier otro.",
  "Paladín de juramento. Ha cruzado el Umbral entre Mundos de la mano del alquimista Hohenheim y lleva el sello de la Alta Concordia en el registro de umbrales.",
  "Afiliado dos veces, la primera anulada. Ascendió a Caminante de Frontera.\n\n§7Algo ha cambiado en él últimamente. Mira al cielo antes de entrar al Gremio. No he preguntado."]},
 { t: "Expediente: Alaric von Draken", a: "Edergart, Secretario", p: [
  "§3§lEXPEDIENTE\nDEL GREMIO\n\n§6§lLord Alaric\nvon Draken\n§8Aventurero\n\n§7Ficha GAV-AV-0003-J.",
  "Noble de casa antigua. Firmó la afiliación y el ascenso el mismo día, pagó sin regatear y no dio más explicaciones de las necesarias.",
  "Aparece y desaparece del Gremio sin que la guardia lo vea entrar. Adrián Esguero jura que nunca le ha abierto la puerta.\n\n§7Su ficha está en regla. Lo demás no es asunto del registro."]}
];

// contratos por aventurero (de gen27)
var CONTRATOS = {
 "Bell Cranel": ["Lo Que Baja de la Cueva", 2], "Asta": ["Maldiciones en el Pantano", 2], "Natsu Dragneel": ["Fuego Ajeno", 3],
 "Yuji Itadori": ["Los Que No Descansan", 3], "Roronoa Zoro": ["La Ruta del Este", 4], "Naofumi Iwatani": ["El Cruce del Río", 4],
 "Frieren": ["Magia Prestada", 5], "Rimuru Tempest": ["Lo Que Empuja a los Monstruos", 5], "Kakashi Hatake": ["Guardianes Enseñados", 6],
 "Toji Fushiguro": ["Contrato sin Nombre", 6], "Kenshin Himura": ["La Aldea Tomada", 7], "Edward Elric": ["El Círculo Sumergido", 7],
 "Guts": ["La Brecha (prueba de Azote)", 7], "Meliodas": ["El Paso Imposible (prueba de Capitán)", 8], "Satoru Gojō": ["El Último Escalón (prueba de Campeón)", 9]
};
var RANGOS = ["", "Aspirante", "Recluta de Camino", "Hoja Rasgada", "Caminante de Frontera", "Rastreador de Ruinas", "Veterano de Ruta", "Guardia de Contratos", "Azote de la Brecha", "Capitán de Vanguardia", "Campeón del Gremio"];

// ---------------- utilidades ----------------
function slLimpio(s) { return ("" + s).replace(/§[0-9a-fk-or]/g, ""); }
function slPaginas(texto, max) {
  max = max || 200; var out = [], cur = "", parr = ("" + texto).split("\n");
  for (var i = 0; i < parr.length; i++) {
    var lin = parr[i];
    if (i > 0) { if (slLimpio(cur + "\n").length > max && cur.length) { out.push(cur); cur = ""; } else if (cur.length) cur += "\n"; }
    var trozos = lin.split(" ");
    for (var j = 0; j < trozos.length; j++) {
      var w = trozos[j]; if (!w.length) continue;
      var sep = (cur.length && cur.charAt(cur.length - 1) != "\n") ? " " : "";
      var cand = cur + sep + w;
      if (slLimpio(cand).length > max && cur.length) { out.push(cur.replace(/\n+$/, "")); cur = w; } else cur = cand;
    }
  }
  if (cur.replace(/\n/g, "").length) out.push(cur.replace(/\n+$/, ""));
  return out;
}
function slSnbt(s) { return "'" + ("" + s).replace(/\\/g, "\\\\").replace(/'/g, "\\'") + "'"; }
function slLibro(titulo, autor, paginas) {
  var TP = Java.type("net.minecraft.nbt.TagParser"), IS = Java.type("net.minecraft.world.item.ItemStack");
  var t = titulo.length > 32 ? titulo.substring(0, 32) : titulo;
  var ps = [];
  for (var i = 0; i < paginas.length && i < 50; i++) ps.push(slSnbt(JSON.stringify({ text: paginas[i] })));
  var s = "{id:\"minecraft:written_book\",Count:1b,tag:{title:" + slSnbt(t) + ",author:" + slSnbt(autor) + ",resolved:1b,generation:0,pages:[" + ps.join(",") + "]}}";
  return IS.m_41712_(TP.m_129359_(s));
}

function slExpediente(npc) {
  var DC = Java.type("noppes.npcs.controllers.DialogController").instance;
  var nombre = "" + npc.getDisplay().getName();
  var pags = ["§3§lEXPEDIENTE\nDEL GREMIO\n\n§a§l" + nombre + "\n§8Aventurero\n\n§7Archivado por Edergart, Secretario del Gremio."];
  var raiz = null;
  try { var d0 = npc.getDialog(0); if (d0) raiz = DC.dialogs.get(java.lang.Integer.valueOf(d0.getId())); } catch (x) { }
  var visto = {}, cola = [], n = 0;
  if (raiz) { cola.push([raiz, 0]); visto[raiz.id] = true; }
  while (cola.length && n < 9) {
    var par = cola.shift(), d = par[0]; n++;
    var tit = ("" + d.title); var tema = tit.indexOf(":") > 0 ? tit.substring(tit.indexOf(":") + 1).trim() : "Primer encuentro";
    var cuerpo = "§l" + tema + "§r\n\n" + d.text;
    var ps = slPaginas(cuerpo, 200); for (var k = 0; k < ps.length; k++) pags.push(ps[k]);
    if (par[1] < 2) {
      for (var o = 0; o < d.options.size(); o++) {
        var op = d.options.get(o); var id = op.dialogId;
        if (id < 0 || visto[id] || /Volver|volver/.test("" + op.title)) continue;
        var nd = DC.dialogs.get(java.lang.Integer.valueOf(id)); if (!nd) continue;
        if (nd.quest != null) continue; // no copiar dialogos que dan misiones
        visto[id] = true; cola.push([nd, par[1] + 1]);
      }
    }
  }
  // frases que se le oyen
  try {
    var js = "" + npc.getEntityNbt().toJsonString(); var re = /"Line": "((?:[^"\\]|\\.)*)"/g, m, fr = [];
    var i0 = js.indexOf("\"NpcLines\""); var seg = i0 >= 0 ? js.substring(i0, i0 + 3000) : "";
    while ((m = re.exec(seg)) && fr.length < 5) fr.push("«" + m[1].replace(/\\"/g, "\"") + "»");
    if (fr.length) { var ps2 = slPaginas("§lSe le ha oído decir§r\n\n" + fr.join("\n\n"), 200); for (var k2 = 0; k2 < ps2.length; k2++) pags.push(ps2[k2]); }
  } catch (x) { }
  var c = CONTRATOS[nombre];
  pags.push("§lNota del secretario§r\n\n" + (c ? "Reparte el contrato §6" + c[0] + "§r a partir del rango §e" + RANGOS[c[1]] + "§r.\n\n" : "No reparte contratos de rango. Habla con él igualmente: sabe cosas.\n\n") + "§7— Edergart");
  return slLibro("Expediente: " + nombre, "Edergart, Secretario", pags);
}

function slRegistroContratos() {
  var QC = Java.type("noppes.npcs.controllers.QuestController").instance; var libros = [], acc = [], tomo = 1;
  var ids = []; for (var q = 63; q <= 125; q++) ids.push(q);
  for (var i = 0; i < ids.length; i++) {
    var x = QC.quests.get(java.lang.Integer.valueOf(ids[i])); if (!x) continue;
    if (ids[i] >= 117 && ids[i] <= 121) continue; // misiones personales, fuera del registro publico
    var ps = slPaginas("§l" + x.title + "§r\n\n" + x.getLogText(), 200); for (var k = 0; k < ps.length; k++) acc.push(ps[k]);
    if (acc.length >= 14) { libros.push(slLibro("Registro de Contratos " + slRomano(tomo), "Edergart, Secretario", ["§3§lREGISTRO DE\nCONTRATOS\n\n§8Tomo " + slRomano(tomo) + "\n\n§7Copia para consulta. El original no sale del mostrador."].concat(acc))); acc = []; tomo++; }
  }
  if (acc.length) libros.push(slLibro("Registro de Contratos " + slRomano(tomo), "Edergart, Secretario", ["§3§lREGISTRO DE\nCONTRATOS\n\n§8Tomo " + slRomano(tomo)].concat(acc)));
  return libros;
}
function slRomano(n) { var r = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]; return r[n] || ("" + n); }

function slBestiario() {
  var QC = Java.type("noppes.npcs.controllers.QuestController").instance; var bichos = {};
  for (var q = 1; q <= 125; q++) {
    var x = QC.quests.get(java.lang.Integer.valueOf(q)); if (!x) continue;
    try { var it = x.questInterface.targets.entrySet().iterator(); while (it.hasNext()) { var en = it.next(); var k = "" + en.getKey(); (bichos[k] = bichos[k] || []).push("" + x.title); } } catch (e) { }
  }
  var nombres = []; for (var b in bichos) nombres.push(b); nombres.sort();
  var libros = [], acc = [], tomo = 1;
  for (var i = 0; i < nombres.length; i++) {
    var lista = bichos[nombres[i]]; var txt = "§4§l" + nombres[i] + "§r\n\nAparece en " + lista.length + (lista.length == 1 ? " contrato" : " contratos") + ":\n§8" + lista.slice(0, 4).join("\n");
    var ps = slPaginas(txt, 200); for (var k = 0; k < ps.length; k++) acc.push(ps[k]);
    if (acc.length >= 14) { libros.push(slLibro("Bestiario del Gremio " + slRomano(tomo), "Cynan", ["§4§lBESTIARIO\nDEL GREMIO\n\n§8Tomo " + slRomano(tomo) + "\n\n§7Lo que hay ahí fuera, según quién lo ha matado."].concat(acc))); acc = []; tomo++; }
  }
  if (acc.length) libros.push(slLibro("Bestiario del Gremio " + slRomano(tomo), "Cynan", ["§4§lBESTIARIO\nDEL GREMIO\n\n§8Tomo " + slRomano(tomo)].concat(acc)));
  return libros;
}

// ---------------- ejecucion por partes: una estanteria cada 10 ticks ----------------
var B = { fase: 0, unicos: [], npcs: [], huecos: [], h: 0, u: 0, r: 0, paso: 1, nExp: 0, log: [], t0: 0, max: 0 };
function slFlush() { var F = Java.type("java.nio.file.Files"), P = Java.type("java.nio.file.Paths"), St = Java.type("java.lang.String"); F.write(P.get("sl_probe_x.txt"), new St(B.log.join("\n")).getBytes("UTF-8")); }
function slSiguiente() {
  // devuelve el siguiente libro: unicos repartidos, el resto relleno
  var restantes = B.huecos.length - B.h, quedan = B.total - B.u;
  if (B.u < B.total && (B.h % B.paso == 0 || restantes <= quedan)) {
    var k = B.u++;
    if (k < B.unicos.length) return B.unicos[k];
    var npc = B.npcs[k - B.unicos.length]; B.nExp++; return slExpediente(npc);
  }
  var rr = (B.r++) % 4, L = rr == 0 ? LORE[6] : (rr == 1 ? LORE[1] : (rr == 2 ? LORE[0] : LORE[2]));
  return slLibro(L.t, L.a, L.p);
}
var __n = 0;
function tick(e) {
  if (B.fase == 9) return;
  var T = java.lang.System.nanoTime() / 1e6;
  try {
    if (B.fase == 0) {
      B.fase = 1;
      var w = e.npc.getWorld(), i;
      for (i = 0; i < LORE.length; i++) if (LORE[i].t != "Manual del Recluta") B.unicos.push(slLibro(LORE[i].t, LORE[i].a, LORE[i].p));
      for (i = 0; i < JUGADORES.length; i++) B.unicos.push(slLibro(JUGADORES[i].t, JUGADORES[i].a, JUGADORES[i].p));
      var reg = slRegistroContratos(), bes = slBestiario();
      for (i = 0; i < reg.length; i++) B.unicos.push(reg[i]);
      for (i = 0; i < bes.length; i++) B.unicos.push(bes[i]);
      var ents = w.getAllEntities(2), vistos = {};
      for (i = 0; i < ents.length; i++) { try { var nn = ents[i], nm = "" + nn.getDisplay().getName(); if (/aventur/i.test("" + nn.getDisplay().getTitle()) && !vistos[nm]) { vistos[nm] = 1; B.npcs.push(nn); } } catch (x) { } }
      B.npcs.sort(function (a, b) { var x = "" + a.getDisplay().getName(), y = "" + b.getDisplay().getName(); return x < y ? -1 : (x > y ? 1 : 0); });
      for (var y = SL_Y1; y >= SL_Y0; y--) for (var x = SL_X0; x <= SL_X1; x++) for (var s = 0; s < 6; s++) B.huecos.push([x, y, s]);
      B.total = B.unicos.length + B.npcs.length;
      B.paso = Math.max(1, Math.floor(B.huecos.length / Math.max(1, B.total)));
      B.log.push("preparado: lore+jugadores+registro+bestiario=" + B.unicos.length + " aventureros NPC=" + B.npcs.length + " registro=" + reg.length + " bestiario=" + bes.length + " (" + Math.round(java.lang.System.nanoTime() / 1e6 - T) + "ms)");
      slFlush(); return;
    }
    if ((++__n) % 10 != 0) return;
    var lv = e.npc.getWorld().getMCLevel(), BP = Java.type("net.minecraft.core.BlockPos");
    var h0 = B.h;
    for (var k = 0; k < 6 && B.h < B.huecos.length; k++) {
      var hu = B.huecos[B.h]; var st = slSiguiente(); B.h++;
      var be = lv.m_7702_(new BP(hu[0], hu[1], SL_Z));
      if (be == null) { B.log.push("sin estanteria en " + hu); continue; }
      be.m_6836_(hu[2], st);
    }
    var ms = Math.round(java.lang.System.nanoTime() / 1e6 - T); if (ms > B.max) B.max = ms;
    if (B.h >= B.huecos.length) { B.fase = 9; B.log.push("FIN: colocados=" + B.h + " unicos=" + B.u + "/" + B.total + " expedientes=" + B.nExp + " ms_max_por_estanteria=" + B.max); slFlush(); }
  } catch (x) { B.fase = 9; B.log.push("ERR en hueco " + B.h + ": " + x); slFlush(); }
}
