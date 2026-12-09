// SexyLand - Guaridas Renacientes
// Cada semana (lunes desde las 06:30, hora de Madrid) regenera las mazmorras que los jugadores
// han explorado desde el ultimo renacer: cofres llenos, spawners y jefes de nuevo.
// Se salta: Valdoria, zonas reclamadas con FTB Chunks (+2 chunks) y estructuras de mas de 64 chunks.
// Funciona con "/place structure" en la posicion original (mismo diseno), de una en una cada 3 s.
var GR_SRV = Java.type("net.minecraftforge.server.ServerLifecycleHooks");
var GR_SYS = Java.type("java.lang.System");
var GR_F = Java.type("java.nio.file.Files"), GR_P = Java.type("java.nio.file.Paths");
var GR_ZONA = Java.type("java.time.ZoneId").of("Europe/Madrid");

var GR_DIA = 1, GR_HORA = 6, GR_MINUTO = 30;   // lunes 06:30
var GR_PASO_MS = 3000;
var GR_PRIMERA = 6000;     // ticks de exploracion (5 min) para resetearla la primera vez
var GR_NUEVO = 2400;       // ticks nuevos (2 min) desde el ultimo renacer para volver a resetearla
var GR_MAX_CHUNKS = 64;
var GR_ALLOW = /^(alexscaves:(underground_cabin|abyssal_ruins)|dungeonsdelight:|betterdungeons:|mowziesmobs:(wrought_chamber|monastery|frostmaw_spawn|umvuthana_grove)|dungeons_enhanced:(dungeon_variant|deep_crypt|elders_temple|ruined_building|sunken_shrine|large_dungeon|desert_tomb|ice_pit|tower_of_the_undead|castle|witch_tower|pirate_ship|black_citadel|flying_dutchman|watch_tower)|feur_dungeon_spawner:|otherworld:|minecraft:(ancient_city|shipwreck|shipwreck_beached|ocean_ruin_warm|ocean_ruin_cold|bastion_remnant|end_city|mansion|pillager_outpost)|idas:(underground_camp\/.*|sunken_ship\/.*|iceandfire\/.*|wizard_tower|desert_pyramid|enchantingtower|abandoned_lighthouse|ancient_portal\/.*)|valoria:|underground_rooms:|legendary_monsters:|irons_spellbooks:|bosses_of_mass_destruction:|cataclysm:|betterfortresses:|betterstrongholds:|integrated_stronghold:|betteroceanmonuments:|dungeons_arise:|dungeons_arise_seven_seas:|block_factorys_bosses:|soulsweapons:|traveloptics:|eeeabsmobs:|born_in_chaos_v1:(infernal_pumpkin|dark_tower_plain|grave_darktitan)|goblins_tyranny:goblinscamp|aquamirae:(outpost|shelter|ship)|medieval_nether:|netherexp:chapel|gtbcs_geomancy_plus:|lost_aether_content:|aether:(bronze|silver|gold)_dungeon|ancient_aether:sentry_laboratory)/;
var GR_DIMS = [["minecraft:overworld", "world/region"], ["minecraft:the_nether", "world/DIM-1/region"], ["minecraft:the_end", "world/DIM1/region"], ["aether:the_aether", "world/dimensions/aether/the_aether/region"], ["otherworld:elemental_nexus", "world/dimensions/otherworld/elemental_nexus/region"]];

function grLog(s) { print("[SexyLand guaridas] " + s); }
function grCmd(c) {
    var S = GR_SRV.getCurrentServer();
    try { return S.m_129892_().m_230957_(S.m_129893_().m_81324_(), c); } catch (x) { grLog(c + " -> " + x); return 0; }
}
function grTell(json) { grCmd("tellraw @a " + json); }
function grLeer(f) { try { return "" + new java.lang.String(GR_F.readAllBytes(GR_P.get(f)), "UTF-8"); } catch (x) { return ""; } }
function grEscribir(f, s) { GR_F.write(GR_P.get(f), new java.lang.String(s).getBytes("UTF-8")); }
function grSemana() {
    var d = java.time.LocalDate.now(GR_ZONA);
    return d.get(java.time.temporal.IsoFields.WEEK_BASED_YEAR) + "-" + d.get(java.time.temporal.IsoFields.WEEK_OF_WEEK_BASED_YEAR);
}
function grToca() {
    var n = java.time.ZonedDateTime.now(GR_ZONA);
    var dow = n.getDayOfWeek().getValue();
    if (dow > GR_DIA) return true;
    return dow == GR_DIA && (n.getHour() > GR_HORA || (n.getHour() == GR_HORA && n.getMinute() >= GR_MINUTO));
}

// ---------- hilo 1: escanear las regiones (lectura, sin tocar el mundo) ----------
function grEscanear() {
    var job = function () {
        var NbtIo = Java.type("net.minecraft.nbt.NbtIo"), CT = Java.type("net.minecraft.nbt.CompoundTag"), DI = Java.type("java.io.DataInput");
        var rd = null, ms = NbtIo.class.getMethods();
        for (var i = 0; i < ms.length; i++) { var p = ms[i].getParameterTypes(); if (p.length == 1 && p[0] == DI.class && ms[i].getReturnType() == CT.class) rd = ms[i]; }
        var out = new java.io.PrintWriter(GR_F.newBufferedWriter(GR_P.get("sl_scan.txt")));
        var nf = 0, nc = 0, err = 0, t0 = GR_SYS.currentTimeMillis();
        for (var d = 0; d < GR_DIMS.length; d++) {
            var dir = GR_P.get(GR_DIMS[d][1]); if (!GR_F.isDirectory(dir)) continue;
            var st = GR_F.newDirectoryStream(dir, "*.mca"), it = st.iterator();
            while (it.hasNext()) {
                var f = it.next(); nf++; var raf = null;
                try {
                    raf = new java.io.RandomAccessFile(f.toFile(), "r"); if (raf.length() < 8192) { raf.close(); raf = null; continue; }
                    var hdr = java.lang.reflect.Array.newInstance(java.lang.Byte.TYPE, 4096); raf.readFully(hdr);
                    for (var c = 0; c < 1024; c++) {
                        var o = ((hdr[c * 4] & 255) << 16) | ((hdr[c * 4 + 1] & 255) << 8) | (hdr[c * 4 + 2] & 255); if (o == 0) continue;
                        try {
                            raf.seek(o * 4096); var len = raf.readInt(), typ = raf.readByte(); if (len <= 1 || len > 8000000) continue;
                            var buf = java.lang.reflect.Array.newInstance(java.lang.Byte.TYPE, len - 1); raf.readFully(buf);
                            var is = new java.io.ByteArrayInputStream(buf);
                            var ins = typ == 2 ? new java.util.zip.InflaterInputStream(is) : (typ == 1 ? new java.util.zip.GZIPInputStream(is) : is);
                            var tag = rd.invoke(null, new java.io.DataInputStream(new java.io.BufferedInputStream(ins))); nc++;
                            var inh = tag.m_128454_("InhabitedTime"), cx = tag.m_128451_("xPos"), cz = tag.m_128451_("zPos");
                            if (inh > 0) out.println("I|" + GR_DIMS[d][0] + "|" + cx + "|" + cz + "|" + inh);
                            if (tag.m_128441_("structures")) {
                                var s = tag.m_128469_("structures").m_128469_("starts"), ks = s.m_128431_().iterator();
                                while (ks.hasNext()) {
                                    var k = ks.next(), sc = s.m_128469_(k); if (("" + sc.m_128461_("id")) == "INVALID") continue;
                                    var ch = sc.m_128437_("Children", 10), b = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9];
                                    for (var j = 0; j < ch.size(); j++) { var bb = ch.m_128728_(j).m_128465_("BB"); if (bb.length < 6) continue; for (var q = 0; q < 3; q++) { if (bb[q] < b[q]) b[q] = bb[q]; if (bb[q + 3] > b[q + 3]) b[q + 3] = bb[q + 3]; } }
                                    out.println("S|" + GR_DIMS[d][0] + "|" + k + "|" + cx + "|" + cz + "|" + b.join(","));
                                }
                            }
                        } catch (x) { err++; }
                    }
                } catch (x) { err++; } finally { if (raf) raf.close(); }
                if (nf % 50 == 0) { out.flush(); grEscribir("sl_scan_prog.txt", nf + " archivos " + nc + " chunks err=" + err); }
            }
            st.close();
        }
        out.close();
        grEscribir("sl_scan_prog.txt", "DONE " + nf + " archivos " + nc + " chunks err=" + err + " " + ((GR_SYS.currentTimeMillis() - t0) / 1000) + "s");
    };
    grEscribir("sl_scan_prog.txt", "EMPEZANDO");
    var th = new java.lang.Thread(new java.lang.Runnable({ run: job })); th.setPriority(1); th.setDaemon(true); th.setName("sl-guaridas-scan"); th.start();
}

// ---------- hilo 2: decidir que mazmorras renacen ----------
function grCola() {
    var job = function () {
        try {
            var inh = new java.util.HashMap(), S = [];
            var rd = GR_F.newBufferedReader(GR_P.get("sl_scan.txt")), l;
            while ((l = rd.readLine()) != null) {
                var p = ("" + l).split("|");
                if (p[0] == "I") inh.put(p[1] + "|" + p[2] + "|" + p[3], Number(p[4]));
                else if (p[0] == "S") S.push(p);
            }
            rd.close();
            // chunks reclamados (FTB Chunks)
            var cl = new java.util.HashSet(), dir = GR_P.get("world/ftbchunks");
            if (GR_F.isDirectory(dir)) {
                var st = GR_F.newDirectoryStream(dir, "*.snbt"), it = st.iterator();
                while (it.hasNext()) {
                    var t = grLeer(it.next().toString()), m = t.match(/chunks: \{([\s\S]*?)\n\t\}/);
                    if (!m) continue;
                    var re = /"?([a-z0-9_:\/.-]+)"?: \[([\s\S]*?)\]/g, dm;
                    while ((dm = re.exec(m[1])) !== null) {
                        var re2 = /x: (-?\d+)[\s\S]*?z: (-?\d+)/g, cm;
                        while ((cm = re2.exec(dm[2])) !== null) cl.add(dm[1] + "|" + cm[1] + "|" + cm[2]);
                    }
                }
                st.close();
            }
            // estado anterior
            var prev = new java.util.HashMap(), est = grLeer("sl_reset_state.txt").split("\n");
            for (var i = 0; i < est.length; i++) { var q = est[i].split("="); if (q.length == 2) prev.put(q[0], Number(q[1])); }
            var cola = [], nuevoEst = [];
            for (var i = 0; i < S.length; i++) {
                var p = S[i], dim = p[1], id = p[2], b = p[5].split(",").map(Number);
                if (!GR_ALLOW.test(id)) continue;
                if (dim == "minecraft:overworld" && b[3] >= 400 && b[0] <= 1060 && b[5] >= -400 && b[2] <= 500) continue;   // Valdoria
                var c0x = b[0] >> 4, c1x = b[3] >> 4, c0z = b[2] >> 4, c1z = b[5] >> 4;
                if ((c1x - c0x + 1) * (c1z - c0z + 1) > GR_MAX_CHUNKS) continue;
                var mx = 0, claim = false;
                for (var x = c0x; x <= c1x; x++) for (var z = c0z; z <= c1z; z++) { var v = inh.get(dim + "|" + x + "|" + z); if (v != null && v > mx) mx = v; }
                for (var x = c0x - 2; x <= c1x + 2 && !claim; x++) for (var z = c0z - 2; z <= c1z + 2; z++) if (cl.contains(dim + "|" + x + "|" + z)) { claim = true; break; }
                if (claim) continue;
                var key = dim + "|" + id + "|" + p[3] + "|" + p[4], antes = prev.get(key);
                var toca = antes == null ? mx >= GR_PRIMERA : mx - antes >= GR_NUEVO;
                if (toca) { cola.push(key + "|" + b.join(",")); nuevoEst.push(key + "=" + mx); prev.remove(key); }
            }
            var itp = prev.entrySet().iterator();
            while (itp.hasNext()) { var en = itp.next(); nuevoEst.push(en.getKey() + "=" + en.getValue()); }
            grEscribir("sl_reset_queue.txt", cola.join("\n"));
            grEscribir("sl_reset_state.txt", nuevoEst.join("\n"));
            grEscribir("sl_reset_qprog.txt", "QDONE " + cola.length);
        } catch (x) { grEscribir("sl_reset_qprog.txt", "QERR " + x); }
    };
    grEscribir("sl_reset_qprog.txt", "EMPEZANDO");
    var th = new java.lang.Thread(new java.lang.Runnable({ run: job })); th.setPriority(1); th.setDaemon(true); th.setName("sl-guaridas-cola"); th.start();
}

// ---------- regenerar una mazmorra ----------
function grNivel(dim) {
    var it = GR_SRV.getCurrentServer().m_129785_().iterator();
    while (it.hasNext()) { var lv = it.next(); if (("" + lv.m_46472_().m_135782_()) == dim) return lv; }
    return null;
}
function grLimpiar(dim, b) {
    // quita (sin botin) los monstruos/jefes viejos para que no se dupliquen; respeta mascotas, NPC y bichos con nombre
    var lv = grNivel(dim); if (lv == null) return 0;
    var AABB = Java.type("net.minecraft.world.phys.AABB"), Mob = Java.type("net.minecraft.world.entity.Mob");
    var l = lv.m_45976_(Mob.class, new AABB(b[0], b[1] - 8, b[2], b[3] + 1, b[4] + 8, b[5] + 1)), n = 0;
    for (var i = 0; i < l.size(); i++) {
        var e = l.get(i);
        try {
            if (e.m_8077_()) continue;
            var cn = "" + e.getClass().getName();
            if (cn.indexOf("customnpcs") >= 0) continue;
            try { if (e.m_21805_ && e.m_21805_() != null) continue; } catch (x) { }
            e.m_146870_(); n++;
        } catch (x) { }
    }
    return n;
}
function grPaso(td, sd) {
    var cola = td.has("gr_cola") ? td.get("gr_cola") : null;
    if (cola == null) { cola = grLeer("sl_reset_queue.txt").split("\n").filter(function (x) { return x.length > 0; }); td.put("gr_cola", cola); }
    var idx = Number(sd.get("gr_idx") || 0), sub = Number(sd.get("gr_sub") || 0);
    if (idx >= cola.length) {
        sd.put("gr_fase", 0); td.remove("gr_cola");
        grLog("renacer terminado: " + cola.length + " mazmorras");
        grTell('["",{"text":"✦ ","color":"gold"},{"text":"Las guaridas han renacido.","color":"gold","bold":true},{"text":" Sus guardianes vuelven a alzarse y sus cofres rebosan de nuevo. Id con cuidado, aventureros.","color":"gray","italic":true}]');
        return;
    }
    var p = cola[idx].split("|"), dim = p[0], id = p[1], cx = Number(p[2]), cz = Number(p[3]), b = p[4].split(",").map(Number);
    var ein = "execute in " + dim + " run ";
    var fl = b[0] + " " + b[2] + " " + b[3] + " " + b[5];
    if (sub == 0) {
        grCmd(ein + "forceload add " + fl);
        sd.put("gr_sub", 1); sd.put("gr_try", 0);
        return;
    }
    var n = grLimpiar(dim, b);
    var ok = grCmd(ein + "place structure " + id + " " + (cx * 16) + " 64 " + (cz * 16));
    var tr = Number(sd.get("gr_try") || 0);
    if (!ok && tr < 2) { sd.put("gr_try", tr + 1); return; }   // quiza no termino de cargar: reintenta
    grCmd(ein + "forceload remove " + fl);
    grLog((idx + 1) + "/" + cola.length + " " + id + " en " + dim + " " + (cx * 16) + "," + (cz * 16) + (ok ? " OK" : " FALLO") + (n ? " (" + n + " bichos viejos retirados)" : ""));
    sd.put("gr_idx", idx + 1); sd.put("gr_sub", 0);
}

// ---------- motor (corre en el tick de cualquier jugador, una vez por paso) ----------
function tick(e) {
    try {
        var w = e.player.getWorld(), td = w.getTempdata(), sd = w.getStoreddata();
        var ahora = GR_SYS.currentTimeMillis();
        if (td.has("gr_t") && ahora - Number(td.get("gr_t")) < GR_PASO_MS) return;
        td.put("gr_t", ahora);
        var fase = Number(sd.get("gr_fase") || 0);
        if (fase == 0) {
            var sem = grSemana();
            if (("" + (sd.get("gr_semana") || "")) != sem && grToca()) {
                sd.put("gr_semana", sem); sd.put("gr_fase", 1); sd.put("gr_t0", ahora);
                grEscanear();
                grLog("renacer semanal " + sem + ": escaneando el mundo");
                grTell('["",{"text":"✦ ","color":"dark_purple"},{"text":"La tierra tiembla...","color":"dark_purple","bold":true},{"text":" Las guaridas de las bestias comienzan a renacer.","color":"gray","italic":true}]');
            }
        } else if (fase == 1) {
            var pr = grLeer("sl_scan_prog.txt");
            if (pr.indexOf("DONE") == 0) { sd.put("gr_fase", 2); sd.put("gr_t0", ahora); grCola(); grLog("escaneo: " + pr); }
            else if (ahora - Number(sd.get("gr_t0")) > 40 * 60000) { sd.put("gr_t0", ahora); grEscanear(); grLog("escaneo reiniciado"); }
        } else if (fase == 2) {
            var q = grLeer("sl_reset_qprog.txt");
            if (q.indexOf("QDONE") == 0) { sd.put("gr_fase", 3); sd.put("gr_idx", 0); sd.put("gr_sub", 0); td.remove("gr_cola"); grLog("cola: " + q); }
            else if (q.indexOf("QERR") == 0) { sd.put("gr_fase", 0); grLog("cola fallida: " + q); }
            else if (ahora - Number(sd.get("gr_t0")) > 10 * 60000) { sd.put("gr_t0", ahora); grCola(); grLog("cola reiniciada"); }
        } else if (fase == 3) {
            grPaso(td, sd);
        }
    } catch (x) { grLog("tick: " + x); }
}
