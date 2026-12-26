// SexyLand: Iguin, la bruja vendedora de libros. Efectos por dialogo y entrega de copias/recambios.
var IGN_FX = /*__FX__*/;
var IGN_COP = /*__COP__*/;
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
