// ---------- Rangos del Gremio ----------
var D_RANGO = 9712, R_RANGO_OK = 9713, R_RANGO_PTS = 9714, R_RANGO_PRUEBAS = 9715, R_RANGO_TRIAL = 9716, R_RANGO_MAX = 9717, R_RANGO_NOAV = 9718;
var RANGOS = ["", "Aspirante", "Recluta de Camino", "Hoja Rasgada", "Caminante de Frontera", "Rastreador de Ruinas",
    "Veterano de Ruta", "Guardia de Contratos", "Azote de la Brecha", "Capitán de Vanguardia", "Campeón del Gremio"];
var R_COLOR = ["gray", "gray", "white", "white", "green", "green", "aqua", "aqua", "dark_purple", "gold", "gold"];
var UMBRAL = { 3: 12, 4: 20, 5: 28, 6: 36, 7: 44, 8: 52, 9: 60, 10: 68 };
var CUOTA_R = { 3: 2, 4: 4, 5: 6, 6: 8, 7: 10, 8: 15, 9: 20, 10: 30 };
var PRUEBAS = {
    4: [["minecraft:compass", 1, "brújula"], ["minecraft:map", 1, "mapa vacío"], ["minecraft:bread", 16, "pan"]],
    5: [["minecraft:spyglass", 1, "catalejo"], ["minecraft:bone", 16, "huesos"], ["minecraft:ender_eye", 2, "ojos de ender"]],
    6: [["minecraft:blaze_rod", 8, "varas de blaze"], ["minecraft:ghast_tear", 2, "lágrimas de ghast"], ["minecraft:crossbow", 1, "ballesta"]],
    7: [["minecraft:diamond", 6, "diamantes"], ["minecraft:netherite_scrap", 2, "chatarra de netherita"], ["minecraft:shield", 1, "escudo"]]
};
var TRIAL = { 8: [88, "Guts"], 9: [90, "Meliodas"], 10: [92, "Satoru Gojō"] };
function puntos(p) { var n = 0; for (var i = 1; i <= 200; i++) { if (i == 29) continue; try { if (p.hasFinishedQuest(i)) n++; } catch (x) { } } return n; }
function rango(p) {
    var nm = "" + p.getName();
    if (esAventurero(p)) {
        var s = Number(__run("scoreboard players get " + nm + " sl_rango")) | 0;
        if (s < 2) { __run("scoreboard players set " + nm + " sl_rango 2"); s = 2; }
        return s;
    }
    return esAfiliado(p) ? 1 : 0;
}
function cuenta(nm, id) { return Number(__run("clear " + nm + " " + id + " 0")) | 0; }
function fichaRango(w, p, codigo, n) {
    var nm = "" + p.getName(), pj = personaje(p);
    var p1 = JSON.stringify([
        { text: "GREMIO DE AVENTUREROS\n", bold: true, color: "dark_aqua" },
        { text: "de Valdoria\n\n", color: "dark_gray", italic: true },
        { text: "FICHA DE AVENTURERO\n\n", bold: true, color: "dark_green" },
        { text: "Nº ", color: "black" }, { text: codigo + "\n\n", bold: true, color: "dark_red" },
        { text: "Nombre: ", color: "dark_gray" }, { text: pj + "\n", color: "black" },
        { text: "(" + nm + ")\n", color: "gray" },
        { text: "Rango: ", color: "dark_gray" }, { text: RANGOS[n] + "\n", bold: true, color: "dark_purple" },
        { text: "Actualizada: ", color: "dark_gray" }, { text: fecha(), color: "black" }
    ]);
    var p2 = JSON.stringify([
        { text: "El titular es Aventurero de pleno derecho del Gremio, con el rango de " + RANGOS[n] + ".\n\n", color: "black" },
        { text: "Cada rango se gana con contratos cumplidos y queda anotado en el registro.\n\n", color: "dark_gray", italic: true },
        { text: "— Edergart\nSecretario del Gremio", color: "dark_aqua" }
    ]);
    var lore1 = JSON.stringify({ text: "Nº " + codigo, color: "green", italic: false });
    var lore2 = JSON.stringify({ text: "Titular: " + pj, color: "gray", italic: false });
    var lore3 = JSON.stringify({ text: "Rango: " + RANGOS[n], color: "light_purple", italic: false });
    __run("clear " + nm + ' minecraft:written_book{sexyland:{ficha_gremio:"aventurero"}}');
    __run("give " + nm + " minecraft:written_book{title:\"Ficha de Aventurero\",author:\"Gremio de Aventureros\",generation:3,resolved:1b," +
        "pages:[" + snbt(p1) + "," + snbt(p2) + "],display:{Lore:[" + snbt(lore1) + "," + snbt(lore2) + "," + snbt(lore3) + "]}," +
        "sexyland:{ficha_gremio:\"aventurero\",numero:\"" + codigo + "\",titular:\"" + nm + "\",uuid:\"" + p.getUUID() + "\",rango:" + n + "}} 1");
}
function logRango(p, n) {
    try {
        var F = Java.type("java.nio.file.Files"), P = Java.type("java.nio.file.Paths"), O = Java.type("java.nio.file.StandardOpenOption");
        var ruta = P.get("sexyland_rangos.csv"), txt = "";
        if (!F.exists(ruta)) txt += "fecha;rango_n;rango;personaje;cuenta;uuid\n";
        txt += fecha() + ";" + n + ";" + RANGOS[n] + ";" + personaje(p) + ";" + p.getName() + ";" + p.getUUID() + "\n";
        F.write(ruta, txt.getBytes("UTF-8"), O.CREATE, O.APPEND);
    } catch (x) { print("[Edergart] logRango: " + x); }
}
function ascenderRango(npc, p) {
    var q = quien(npc), nm = "" + p.getName(), w = npc.getWorld();
    if (!esAventurero(p)) { p.showDialog(R_RANGO_NOAV, q); return; }
    var r = rango(p);
    if (r >= 10) { p.showDialog(R_RANGO_MAX, q); return; }
    var n = r + 1, pts = puntos(p);
    p.message("§3⚔ Rango actual: §f" + RANGOS[r] + " §8→ §7siguiente: §e" + RANGOS[n]);
    p.message("§7Contratos cumplidos: §f" + pts + " §8/ §e" + UMBRAL[n]);
    if (pts < UMBRAL[n]) { p.message("§cTe faltan " + (UMBRAL[n] - pts) + " contratos. Busca aventureros con §6estrella§c sobre la cabeza."); p.showDialog(R_RANGO_PTS, q); return; }
    if (TRIAL[n] && !p.hasFinishedQuest(TRIAL[n][0])) { p.message("§cFalta el contrato de prueba: pídeselo a §6" + TRIAL[n][1] + "§c en el Gremio."); p.showDialog(R_RANGO_TRIAL, q); return; }
    var falta = [], pr = PRUEBAS[n] || [];
    for (var i = 0; i < pr.length; i++) { var c = cuenta(nm, pr[i][0]); if (c < pr[i][1]) falta.push(pr[i][1] + " " + pr[i][2] + " (tienes " + c + ")"); }
    var cu = CUOTA_R[n] || 0;
    if (oro(nm) < cu) falta.push(cu + " monedas de oro de cuota (tienes " + oro(nm) + ")");
    if (falta.length) { p.message("§cPara " + RANGOS[n] + " faltan: §f" + falta.join("§7, §f")); p.showDialog(R_RANGO_PRUEBAS, q); return; }
    for (var j = 0; j < pr.length; j++) __run("clear " + nm + " " + pr[j][0] + " " + pr[j][1]);
    if (cu > 0) { __run("clear " + nm + " " + ORO + " " + cu); depositar(w, cu); }
    __run("scoreboard players set " + nm + " sl_rango " + n);
    p.addTag("sl_rango_" + n);
    var f = buscarFicha(p);
    if (f) fichaRango(w, p, f[0], n);
    logRango(p, n);
    var pj = personaje(p);
    __run("tellraw @a " + JSON.stringify(["", { text: "⚔ Gremio de Aventureros: ", color: "dark_aqua", bold: true }, { text: pj, color: "yellow" },
        { text: " asciende a ", color: "gray" }, { text: RANGOS[n], color: R_COLOR[n], bold: true }, { text: ".", color: "gray" }]));
    try { w.playSoundAt(p.getPos(), "minecraft:ui.toast.challenge_complete", 1.0, 1.0); } catch (x) { }
    p.message("§a⚔ Ahora eres " + RANGOS[n] + " del Gremio.");
    p.showDialog(R_RANGO_OK, q);
}
