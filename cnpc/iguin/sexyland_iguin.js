// SexyLand: Iguin, la bruja vendedora de libros. Efectos por dialogo y entrega de copias/recambios.
var IGN_FX = {"10530": "raiz", "10531": "raiz", "10532": "raiz", "10533": "raiz", "10534": "raiz", "10535": "raiz", "10536": "raiz", "10537": "raiz", "10538": "raiz", "10539": "raiz", "10540": "raiz", "10560": "lore", "10541": "intimo", "10542": "lore", "10543": "triste", "10544": "lore", "10545": "lore", "10546": "ojo", "10552": "lore", "10547": "rey", "10548": "rey", "10549": "horno", "10550": "sombras", "10551": "intimo", "10570": "oferta", "10571": "acepta", "10600": "estado", "10572": "oferta", "10573": "acepta", "10601": "estado", "10574": "oferta", "10575": "acepta", "10602": "estado", "10576": "oferta", "10577": "acepta", "10603": "estado", "10578": "oferta", "10579": "acepta", "10604": "estado", "10580": "oferta", "10581": "acepta", "10605": "estado", "10582": "oferta", "10583": "acepta", "10606": "estado", "10584": "oferta", "10585": "acepta", "10607": "estado", "10586": "oferta", "10587": "acepta", "10608": "estado", "10588": "oferta", "10589": "acepta", "10609": "estado", "10590": "oferta", "10591": "acepta", "10610": "estado", "10592": "oferta", "10593": "acepta", "10611": "estado", "10594": "oferta", "10595": "acepta", "10612": "estado", "10596": "oferta", "10597": "acepta", "10613": "estado", "10620": "triste", "10621": "triste", "10622": "triste", "10623": "triste", "10650": "final", "10651": "final", "10652": "final", "10653": "final", "10654": "final", "10655": "final", "10656": "final", "10657": "final", "10658": "final", "10659": "final", "10561": "hub", "10562": "lore", "10624": "estado", "10625": "estado", "10626": "estado", "10627": "estado", "10628": "estado", "10631": "estado", "10632": "estado", "10633": "estado", "10634": "estado", "10635": "estado", "10636": "estado", "10637": "estado", "10638": "estado", "10639": "estado", "10640": "estado", "10641": "estado", "10642": "estado"};
var IGN_COP = {"10624": {"pag": "escriba", "q": 136}, "10625": {"pag": "doncella", "q": 139}, "10626": {"pag": "bestia", "q": 143}, "10627": {"pag": "carcelero", "q": 146}, "10628": {"bolsa": 1, "q": 147}, "10631": {"copia": 1, "q": 134}, "10632": {"copia": 2, "q": 135}, "10633": {"copia": 3, "q": 136}, "10634": {"copia": 4, "q": 137}, "10635": {"copia": 6, "q": 139}, "10636": {"copia": 7, "q": 140}, "10637": {"copia": 8, "q": 141}, "10638": {"copia": 9, "q": 142}, "10639": {"copia": 10, "q": 143}, "10640": {"copia": 12, "q": 145}, "10641": {"copia": 13, "q": 146}, "10642": {"copia": 14, "q": 147}};
var IGN_SRV = Java.type("net.minecraftforge.server.ServerLifecycleHooks");
var IGN_SYS = Java.type("java.lang.System");
function ignRun(c) {
    var S = IGN_SRV.getCurrentServer();
    try { return S.m_129892_().m_230957_(S.m_129893_().m_81324_(), c); } catch (x) { IGN_SYS.out.println("[SexyLand iguin] " + c + " -> " + x); return 0; }
}
function ignFn(p, f) { ignRun("execute as " + p.getName() + " at @s run function sexyland:iguin/" + f); }
function ignTiene(p, f) {
    var inv = p.getMCEntity().m_150109_();
    for (var i = 0; i < inv.m_6643_(); i++) { var st = inv.m_8020_(i); if (!st.m_41619_() && f(st)) return true; }
    return false;
}
function interact(e) {
    try { ignRun("scoreboard players add " + e.player.getName() + " sl_yami 0"); } catch (x) { IGN_SYS.out.println("[SexyLand iguin] " + x); }
}
function dialog(e) {
    try {
        var id = e.dialog.getId(), p = e.player, fx = IGN_FX[id];
        if (fx) ignFn(p, fx);
        var c = IGN_COP[id]; if (!c) return;
        var td = p.getTempdata(), sd = p.getStoreddata(), t = IGN_SYS.currentTimeMillis();
        if (td.has("ign_t") && t - Number(td.get("ign_t")) < 1500) return;   // el cliente puede repetir el evento
        td.put("ign_t", t);
        if (c.pag) {
            if (!p.hasActiveQuest(c.q)) return;
            if (ignTiene(p, function (st) { var g = st.m_41783_(); return g != null && ("" + g.m_128461_("sl_iguin_pag")) == c.pag; })) { p.message("§5Iguin:§7 Ya llevas esa página encima. Mira en el otro bolsillo."); return; }
            ignFn(p, "pagina_" + c.pag);
        } else if (c.bolsa) {
            if (!p.hasActiveQuest(c.q)) return;
            if (ignTiene(p, function (st) { return ("" + st.m_41720_()) == "finger_pouch"; })) { p.message("§5Iguin:§7 La bolsa la llevas encima. Late, ¿no la notas?"); return; }
            var u = sd.has("ign_bolsa") ? Number(sd.get("ign_bolsa")) : 0;
            if (t - u < 600000) { p.message("§5Iguin:§7 La tinta aún no está seca. Vuelve en §e" + Math.ceil((600000 - (t - u)) / 60000) + " min§7."); return; }
            sd.put("ign_bolsa", t); ignFn(p, "bolsa");
        } else if (c.copia) {
            if (!p.hasFinishedQuest(c.q)) return;
            var v = sd.has("ign_copia") ? Number(sd.get("ign_copia")) : 0;
            if (t - v < 86400000) { var m = Math.ceil((86400000 - (t - v)) / 60000); p.message("§5Iguin:§7 Hoy ya he copiado para ti. Mi muñeca estará lista en §e" + Math.floor(m / 60) + " h " + (m % 60) + " min§7."); return; }
            sd.put("ign_copia", t); ignFn(p, "copia_" + c.copia);
            p.message("§5Iguin:§7 Aquí tienes. Y esta vez, al grimorio.");
        }
    } catch (x) { IGN_SYS.out.println("[SexyLand iguin] dialogo: " + x); }
}
