// SexyLand - Sellos de Invocacion: papel con NBT {sexyland:{sello:"modid:jefe"}}.
// Clic derecho con el sello en la mano principal: invoca al jefe delante del jugador y gasta el sello.
var SLS_SRV = Java.type("net.minecraftforge.server.ServerLifecycleHooks");
var SLS_SYS = Java.type("java.lang.System");

// Zonas donde NO se puede invocar (ciudades, arena, catedral...)
var SLS_PROHIBIDO = [
    { x1: 500, x2: 960, z1: -300, z2: 400 }   // Valdoria y alrededores (castillo, catedral, gremio, arena, torre)
];
var SLS_ESPERA_MS = 24 * 60 * 60 * 1000;     // 24 horas entre sellos por jugador

// Jefes que solo funcionan en agua
var SLS_AGUA = ["alexscaves:hullbreaker", "block_factorys_bosses:kraken"];
// NBT extra al invocar (la Reina Valquiria sin "Ready" no pelea si no tienes medallas)
var SLS_EXTRA = { "aether:valkyrie_queen": ",Ready:1b" };

function slsCmd(c) {
    var S = SLS_SRV.getCurrentServer();
    try { return S.m_129892_().m_230957_(S.m_129893_().m_81324_(), c); } catch (x) { print("[SexyLand sellos] " + x); return 0; }
}

function slsSello(item) {
    // OJO: no usar item.getNbt(): crea una etiqueta vacia {} en cualquier objeto y luego no se apila.
    try {
        if (!item || item.isEmpty()) return null;
        if (("" + item.getName()) != "minecraft:paper") return null;
        var t = item.getMCItemStack().m_41783_();          // getTag() (null si no tiene)
        if (t == null || !t.m_128441_("sexyland")) return null;
        var s = t.m_128469_("sexyland");
        if (!s.m_128441_("sello")) return null;
        return "" + s.m_128461_("sello");
    } catch (x) { return null; }
}

// Limpieza: quita las etiquetas vacias {} que dejo la version anterior (impedian apilar)
function slsLimpiarStack(mc) {
    try {
        if (mc == null || mc.m_41619_()) return 0;
        var t = mc.m_41783_();
        if (t != null && t.m_128456_()) { mc.m_41751_(null); return 1; }
    } catch (x) { }
    return 0;
}
function slsLimpiarJugador(p) {
    var n = 0;
    try {
        var inv = p.getMCEntity().m_150109_();
        for (var i = 0; i < inv.m_6643_(); i++) n += slsLimpiarStack(inv.m_8020_(i));
    } catch (x) { }
    return n;
}

function slsInvocar(p, jefe) {
    var nm = "" + p.getName();
    var td = p.getTempdata(), sd = p.getStoreddata();
    var ahora = SLS_SYS.currentTimeMillis();
    if (td.has("sls_t") && ahora - Number(td.get("sls_t")) < 1500) return true;   // evita doble clic
    td.put("sls_t", ahora);
    var x = p.getX(), z = p.getZ();
    for (var i = 0; i < SLS_PROHIBIDO.length; i++) {
        var Z = SLS_PROHIBIDO[i];
        if (x >= Z.x1 && x <= Z.x2 && z >= Z.z1 && z <= Z.z2) {
            p.message("§c✖ El sello se niega a romperse tan cerca de Valdoria. Aléjate de la ciudad para invocar a la bestia.");
            return true;
        }
    }
    var ult = sd.has("sls_ult") ? Number(sd.get("sls_ult")) : 0;
    if (ahora - ult < SLS_ESPERA_MS) {
        var s = Math.ceil((SLS_ESPERA_MS - (ahora - ult)) / 1000);
        var hh = Math.floor(s / 3600), mm = Math.floor((s % 3600) / 60);
        p.message("§c✖ Tu espíritu aún tiembla por la última invocación. Espera " + (hh > 0 ? hh + " h " : "") + mm + " min.");
        return true;
    }
    // posicion delante del jugador (8 bloques)
    var yaw = p.getRotation() * Math.PI / 180;
    var bx = x - Math.sin(yaw) * 8, bz = z + Math.cos(yaw) * 8, by = p.getY() + 1;
    // Jefes marinos: solo en agua (fuera del agua quedan ocultos o mueren)
    if (SLS_AGUA.indexOf(jefe) >= 0) {
        var w = p.getWorld(), hay = false;
        for (var dy = 1; dy >= -4 && !hay; dy--) {
            var b = w.getBlock(Math.floor(bx), Math.floor(p.getY()) + dy, Math.floor(bz));
            if (b && ("" + b.getName()) == "minecraft:water") { hay = true; by = Math.floor(p.getY()) + dy; }
        }
        if (!hay) {
            p.message("§c✖ Esta bestia vive en las profundidades. Ponte en la orilla o en una barca mirando hacia aguas profundas y rompe el sello.");
            return true;
        }
    }
    var extra = SLS_EXTRA[jefe] || "";
    var ok = slsCmd("execute in " + p.getMCEntity().m_9236_().m_46472_().m_135782_() + " run summon " + jefe + " " + bx.toFixed(1) + " " + by.toFixed(1) + " " + bz.toFixed(1) + " {Tags:[\"sl_sello\"],PersistenceRequired:1b" + extra + "}");
    if (!ok) { p.message("§c✖ El sello chisporrotea, pero nada responde. (Avisa a un admin: " + jefe + ")"); return true; }
    sd.put("sls_ult", ahora);
    var it = p.getMainhandItem();
    it.setStackSize(it.getStackSize() - 1);
    slsCmd("execute at " + nm + " run playsound minecraft:entity.wither.spawn hostile @a[distance=..48] ~ ~ ~ 0.8 0.8");
    slsCmd("execute at " + nm + " run particle minecraft:soul_fire_flame " + bx.toFixed(1) + " " + by.toFixed(1) + " " + bz.toFixed(1) + " 1 2 1 0.05 120 force");
    p.message("§4☠ §cEl sello se quiebra entre tus dedos... §l¡algo despierta!");
    print("[SexyLand sellos] " + nm + " invoca " + jefe + " en " + Math.round(bx) + "," + Math.round(by) + "," + Math.round(bz));
    return true;
}

var SLS_ACTIVO = false;   // los sellos se retiraron: ahora las mazmorras se regeneran cada semana

function interact(e) {
    try {
        var p = e.player;
        var jefe = slsSello(p.getMainhandItem());
        if (!jefe) return;
        e.setCanceled(true);
        if (!SLS_ACTIVO) { p.message("§8✦ §7El sello está frío y mudo. Las bestias ya no duermen en el papel: §6sus guaridas renacen cada semana§7."); return; }
        slsInvocar(p, jefe);
    } catch (x) { print("[SexyLand sellos] interact: " + x); }
}

function login(e) { try { slsLimpiarJugador(e.player); } catch (x) { } }

function containerOpen(e) {
    try {
        var c = e.container, n = 0;
        for (var i = 0; i < c.getSize(); i++) {
            var it = c.getSlot(i);
            if (it && !it.isEmpty()) n += slsLimpiarStack(it.getMCItemStack());
        }
        slsLimpiarJugador(e.player);
    } catch (x) { }
}

function tick(e) {
    try {
        var td = e.player.getTempdata(), ahora = SLS_SYS.currentTimeMillis();
        if (td.has("sls_limp") && ahora - Number(td.get("sls_limp")) < 30000) return;
        td.put("sls_limp", ahora);
        slsLimpiarJugador(e.player);
    } catch (x) { }
}
