// SexyLand: senda "Horno: Abierto" de Iguin (misiones 134-147). Objetivos dinamicos y guardianes de las Paginas Selladas.
var IGJ_CONF = {"134": [{"k": "Hechiceros hostiles", "n": 15, "t": "kill", "ids": ["minecraft:witch", "minecraft:evoker", "minecraft:illusioner", "irons_spellbooks:necromancer", "irons_spellbooks:archevoker", "irons_spellbooks:cultist", "irons_spellbooks:pyromancer", "irons_spellbooks:cryomancer", "irons_spellbooks:apothecarist", "irons_spellbooks:magehunter_vindicator", "valoria:sorcerer", "valoria:necromancer", "gtbcs_geomancy_plus:geomancer", "traveloptics:aquamancer", "traveloptics:fading_mage", "cataclysm:nameless_sorcerer", "born_in_chaos_v1:missioner", "born_in_chaos_v1:spirit_guide", "iceandfire:dread_lich", "eeeabsmobs:corpse_warlock", "eeeabsmobs:immortal_shaman"]}, {"k": "Sombra de Qifrey", "n": 1, "t": "habla", "npc": "qifrey"}, {"k": "Sombra de Mildr", "n": 1, "t": "habla", "npc": "mildr"}, {"k": "Sombra de Cassian", "n": 1, "t": "habla", "npc": "cassian"}], "136": [{"k": "Monstruos abatidos de noche", "n": 25, "t": "kill", "cond": "noche"}, {"k": "El Escriba sin Ojos", "n": 1, "t": "ritual", "g": "escriba"}], "137": [{"k": "Abatidos con la magia del Rey", "n": 20, "t": "kill", "cond": "magia"}, {"k": "Abatidos sin peto", "n": 15, "t": "kill", "cond": "sinpeto"}], "139": [{"k": "Illagers", "n": 15, "t": "kill", "ids": ["minecraft:pillager", "minecraft:vindicator", "minecraft:evoker", "minecraft:ravager", "minecraft:illusioner", "irons_spellbooks:magehunter_vindicator", "irons_spellbooks:archevoker"]}, {"k": "La Doncella de los Mil Cortes", "n": 1, "t": "ritual", "g": "doncella"}], "140": [{"k": "Abatidos en la oscuridad", "n": 40, "t": "kill", "cond": "oscuro"}, {"k": "Sombra de Satoru Gojō", "n": 1, "t": "habla", "npc": "gojo"}, {"k": "Sombra de Toji Fushiguro", "n": 1, "t": "habla", "npc": "toji"}], "141": [{"k": "Shikigamis domados", "n": 2, "t": "doma"}], "143": [{"k": "Shikigamis domados en total", "n": 4, "t": "doma"}, {"k": "La Bestia de la Rueda Rota", "n": 1, "t": "ritual", "g": "bestia"}], "144": [{"k": "Sombra de Yuji Itadori", "n": 1, "t": "habla", "npc": "yuji"}, {"k": "Sombra de Aquel que Todo lo Ve", "n": 1, "t": "habla", "npc": "todo lo ve"}, {"k": "Jefes del mundo distintos", "n": 3, "t": "jefes", "ids": ["minecraft:wither", "minecraft:warden", "minecraft:ender_dragon", "minecraft:elder_guardian", "cataclysm:ender_guardian", "cataclysm:ignis", "cataclysm:netherite_monstrosity", "cataclysm:the_harbinger", "cataclysm:the_leviathan", "cataclysm:ancient_remnant", "cataclysm:maledictus", "cataclysm:scylla", "bosses_of_mass_destruction:gauntlet", "bosses_of_mass_destruction:lich", "bosses_of_mass_destruction:obsidilith", "bosses_of_mass_destruction:void_blossom", "block_factorys_bosses:infernal_dragon", "block_factorys_bosses:kraken", "block_factorys_bosses:sandworm", "block_factorys_bosses:underworld_knight", "block_factorys_bosses:yeti", "soulsweapons:accursed_lord_boss", "soulsweapons:draugr_boss", "soulsweapons:night_shade", "soulsweapons:returning_knight", "soulsweapons:moonknight", "soulsweapons:chaos_monarch", "soulsweapons:day_stalker", "soulsweapons:night_prowler", "mowziesmobs:ferrous_wroughtnaut", "mowziesmobs:frostmaw", "mowziesmobs:umvuthi", "irons_spellbooks:dead_king", "irons_spellbooks:fire_boss", "eeeabsmobs:immortal", "eeeabsmobs:nameless_guardian", "traveloptics:the_nightwarden", "traveloptics:aqua_grandmaster", "traveloptics:voidshelf_golem", "traveloptics:enraged_dead_king", "gtbcs_geomancy_plus:geo_grandmaster", "iceandfire:hydra", "iceandfire:gorgon", "legendary_monsters:ancient_guardian", "legendary_monsters:frostbitten_golem", "legendary_monsters:overgrown_colossus", "legendary_monsters:skeletosaurus", "legendary_monsters:withered_abomination", "legendary_monsters:posessed_paladin", "legendary_monsters:warped_fungussus", "legendary_monsters:cloud_golem", "legendary_monsters:dune_sentinel", "legendary_monsters:endersent", "legendary_monsters:shulker_mimic", "legendary_monsters:lava_eater"]}], "145": [{"k": "Blazes en el Nether", "n": 25, "t": "kill", "ids": ["minecraft:blaze"], "cond": "nether"}, {"k": "Esqueletos wither en el Nether", "n": 10, "t": "kill", "ids": ["minecraft:wither_skeleton"], "cond": "nether"}, {"k": "Ghasts en el Nether", "n": 5, "t": "kill", "ids": ["minecraft:ghast"], "cond": "nether"}], "146": [{"k": "Abatidos con la magia del Rey", "n": 40, "t": "kill", "cond": "magia"}, {"k": "El Carcelero de la Carne", "n": 1, "t": "ritual", "g": "carcelero"}], "147": [{"k": "Ryomen Sukuna", "n": 1, "t": "sukuna"}]};
var IGJ_PAG = {"136": "escriba", "139": "doncella", "143": "bestia", "146": "carcelero"};
var IGJ_SPELLS = ["jie", "ba", "grid_slash", "slash_infinity", "zero_jie", "world_slash", "malevolent_shrine", "hollow_wicker_basket", "zao_kai", "ten_shadows", "shadow_dogs", "shadow_nue", "shadow_toad", "shadow_great_serpent", "shadow_max_elephant", "shadow_rabbit_escape", "shadow_round_deer", "shadow_piercing_ox", "shadow_tiger_funeral_white"];
var IGJ_SRV = Java.type("net.minecraftforge.server.ServerLifecycleHooks");
var IGJ_SYS = Java.type("java.lang.System");
var IGJ_REG = Java.type("net.minecraftforge.registries.ForgeRegistries");
var IGJ_LIV = Java.type("net.minecraft.world.entity.LivingEntity").class;
var IGJ_PLY = Java.type("net.minecraft.world.entity.player.Player").class;
var IGJ_ITE = Java.type("net.minecraft.world.entity.item.ItemEntity").class;
var IGJ_BP = Java.type("net.minecraft.core.BlockPos");
var IGJ_UUID = Java.type("java.util.UUID");
var IGJ_CHEST = Java.type("net.minecraft.world.entity.EquipmentSlot").valueOf("CHEST");
var IGJ_ATT = Java.type("net.minecraft.world.entity.ai.attributes.Attributes");
var IGJ_ULT = 147;

// Guardianes: v = vida base (se multiplica por jugadores cerca), tope = % maximo de vida que pueden perder por segundo
var IGJ_G = {
    escriba:   { id: "irons_spellbooks:archevoker",     n: "El Escriba sin Ojos",           v: 500,  atk: 12, tope: 0.05,  s: "minecraft:husk",                             sn: "Renglón Roto",     sc: 3, sv: 40,  marca: 1, dano: 0.22, cada: 11000, col: "purple" },
    doncella:  { id: "irons_spellbooks:citadel_keeper", n: "La Doncella de los Mil Cortes", v: 900,  atk: 18, tope: 0.04,  s: "minecraft:stray",                            sn: "Puntada Suelta",   sc: 4, sv: 50,  marca: 3, dano: 0.25, cada: 10000, col: "white" },
    bestia:    { id: "minecraft:ravager",               n: "La Bestia de la Rueda Rota",    v: 1400, atk: 24, tope: 0.035, s: "born_in_chaos_v1:dread_hound_not_despawn",   sn: "Sombra sin Dueño", sc: 4, sv: 60,  marca: 2, dano: 0.28, cada: 9000,  col: "yellow", adapta: true },
    carcelero: { id: "irons_spellbooks:dead_king",      n: "El Carcelero de la Carne",      v: 2200, atk: 26, tope: 0.025, s: "minecraft:wither_skeleton",                  sn: "Dedo Cortado",     sc: 5, sv: 80,  marca: 2, dano: 0.30, cada: 9000,  col: "red", adapta: true, santuario: true }
};
var IGJ_F = {};      // combates activos: uuid -> estado
var IGJ_V = {};      // jefes vistos cerca: uuid -> {e, id, js}
var IGJ_VIG = 0;

function igjLog(x) { IGJ_SYS.out.println("[SexyLand iguin] " + x); }
function igjRun(c) {
    var S = IGJ_SRV.getCurrentServer();
    try { return S.m_129892_().m_230957_(S.m_129893_().m_81324_(), c); } catch (x) { igjLog(c + " -> " + x); return 0; }
}
function igjFn(p, f) { igjRun("execute as " + p.getName() + " at @s run function sexyland:iguin/" + f); }
function igjId(ent) { return "" + IGJ_REG.ENTITY_TYPES.getKey(ent.m_6095_()); }
function igjDim(l) { return "" + l.m_46472_().m_135782_(); }
function igjNorm(s) { return ("" + s).replace(/\u00a7./g, "").toLowerCase().replace(/á/g, "a").replace(/é/g, "e").replace(/í/g, "i").replace(/[óō]/g, "o").replace(/ú/g, "u"); }
function igjActiva(p) { for (var q in IGJ_CONF) if (p.hasActiveQuest(Number(q))) return Number(q); return -1; }

// ---------- progreso ----------
function igjObj(p, q, k) {
    var qs = p.getActiveQuests();
    for (var i = 0; i < qs.length; i++) {
        if (qs[i].getId() != q) continue;
        var os = qs[i].getObjectives(p);
        for (var j = 0; j < os.length; j++) if (("" + os[j].getText()).indexOf(k + ":") == 0) return os[j];
    }
    return null;
}
function igjFija(p, q, o, val) {
    var ob = igjObj(p, q, o.k); if (!ob) return false;
    var a = ob.getProgress(); val = Math.min(o.n, val); if (val <= a) return false;
    ob.setProgress(java.lang.Integer.valueOf(val).intValue());
    igjRun('title ' + p.getName() + ' actionbar ["",{"text":"✒ ' + o.k + ': ","color":"light_purple"},{"text":"' + val + ' / ' + o.n + '","color":"' + (val >= o.n ? 'green' : 'gold') + '","bold":true}]');
    if (val >= o.n) igjRun("execute at " + p.getName() + " run playsound minecraft:item.book.page_turn master " + p.getName() + " ~ ~ ~ 1 0.7");
    return true;
}
function igjSuma(p, q, o) { var ob = igjObj(p, q, o.k); return ob ? igjFija(p, q, o, ob.getProgress() + 1) : false; }

function igjCond(p, v, c) {
    if (!c) return true;
    var mp = p.getMCEntity(), l = v.m_9236_();
    if (c == "noche") { var t = Number(l.m_46468_()) % 24000; return igjDim(l) == "minecraft:overworld" && t >= 12500 && t <= 23500; }
    if (c == "sinpeto") return mp.m_6844_(IGJ_CHEST).m_41619_();
    if (c == "nether") return igjDim(l) == "minecraft:the_nether";
    if (c == "oscuro") { var b = v.m_20183_(); return !l.m_45527_(b) && l.m_46803_(b) <= 4; }
    if (c == "magia") { var s = p.getTempdata().get("igj_magia"); return s != null && ("" + s) == ("" + v.m_20148_()); }
    return false;
}
function igjEsMagiaRey(ds) {
    try {
        if (("" + ds.getClass().getName()).indexOf("SpellDamageSource") >= 0 && ("" + ds.spell().getSpellId()).indexOf("furnace_open:") == 0) return true;
        var k = ds.m_269150_().m_203543_(); if (k.isPresent() && ("" + k.get().m_135782_()).indexOf("furnace_open:") == 0) return true;
        var d = ds.m_7640_(); if (d != null && igjId(d).indexOf("furnace_open:") == 0) return true;
    } catch (x) { }
    return false;
}
function igjHostil(v) { return Java.type("net.minecraft.world.entity.monster.Enemy").class.isInstance(v); }

function kill(e) {
    try {
        var p = e.player, q = igjActiva(p); if (q < 0) return;
        var v = e.entity.getMCEntity(); if (v == null) return;
        var tg = v.m_19880_(); if (tg.contains("sl_arena_mob") || tg.contains("iguin_siervo") || tg.contains("iguin_guardian")) return;
        var id = igjId(v), os = IGJ_CONF[q];
        for (var i = 0; i < os.length; i++) {
            var o = os[i]; if (o.t != "kill") continue;
            if (o.ids ? o.ids.indexOf(id) < 0 : !igjHostil(v)) continue;
            if (igjCond(p, v, o.cond)) igjSuma(p, q, o);
        }
        igjJefeCaido(v, id, [p]);
    } catch (x) { igjLog("kill: " + x); }
}

// jefes del mundo y Sukuna: cuenta para todos los lectores cercanos
function igjJefeCaido(v, id, ps) {
    var u = "" + v.m_20148_();
    for (var i = 0; i < ps.length; i++) {
        var p = ps[i], q = igjActiva(p); if (q < 0) continue;
        var os = IGJ_CONF[q], sd = p.getStoreddata();
        for (var j = 0; j < os.length; j++) {
            var o = os[j];
            if (o.t == "sukuna" && id == "furnace_open:sukuna") igjFija(p, q, o, 1);
            if (o.t == "jefes" && o.ids.indexOf(id) >= 0) {
                var l = sd.has("igj_jefes") ? "" + sd.get("igj_jefes") : "";
                if (l.split("|").indexOf(id) >= 0) continue;
                l += (l ? "|" : "") + id; sd.put("igj_jefes", l);
                igjFija(p, q, o, l.split("|").length);
            }
        }
    }
    if (id == "furnace_open:sukuna") { IGJ_V[u] = IGJ_V[u] || { e: v, id: id, js: {} }; igjBotinRey(v); }
}
// El botin del Rey ya lo da Iguin capitulo a capitulo: se retira lo que suelta su cuerpo (los de este mod sin marca de mision)
function igjBotinRey(v) {
    try {
        var l = v.m_9236_().m_45976_(IGJ_ITE, v.m_20191_().m_82377_(12, 12, 12));
        for (var i = 0; i < l.size(); i++) {
            var st = l.get(i).m_32055_(), t = st.m_41783_(), ts = t ? "" + t : "", id = "" + IGJ_REG.ITEMS.getKey(st.m_41720_());
            if (ts.indexOf("sl_mision") >= 0) continue;
            if (id.indexOf("furnace_open:") == 0 || ts.indexOf('"furnace_open:') >= 0) l.get(i).m_146870_();
        }
    } catch (x) { igjLog("botin: " + x); }
}
function igjVigilaJefes(p, q, ids) {
    var mp = p.getMCEntity(), l = mp.m_9236_().m_45976_(IGJ_LIV, mp.m_20191_().m_82377_(56, 40, 56)), nm = "" + p.getName();
    for (var i = 0; i < l.size(); i++) {
        var v = l.get(i), id = igjId(v); if (ids.indexOf(id) < 0) continue;
        var tg = v.m_19880_(); if (tg.contains("iguin_guardian") || tg.contains("sl_arena_mob")) continue;
        var u = "" + v.m_20148_(), o = IGJ_V[u] || (IGJ_V[u] = { e: v, id: id, js: {} });
        o.e = v; o.js[nm] = 1;
        // en ciudad no se permite; en otras dimensiones los mods multiplican su vida y armadura (x3) y seria imposible
        var fuera = igjDim(v.m_9236_()) != "minecraft:overworld";
        if (id == "furnace_open:sukuna" && (fuera || igjEnCiudad(v.m_20185_(), v.m_20189_(), v.m_9236_()))) {
            v.m_146870_(); delete IGJ_V[u]; p.getStoreddata().remove("ign_bolsa"); igjFn(p, "bolsa");
            p.message(fuera ? "§5✒ El Rey no reconoce este mundo como su mesa. §7La bolsa vuelve a tus manos: ábrela bajo el cielo de Eldoria." : "§5✒ La tinta se niega a tomar cuerpo tan cerca de Valdoria. §7La bolsa vuelve a tus manos: llévala mucho más lejos.");
        }
    }
    for (var k in IGJ_V) {
        var w = IGJ_V[k]; if (!w.js[nm]) continue;
        var r = w.e.m_146911_();
        if (w.e.m_21224_() || (r != null && ("" + r) == "KILLED")) {
            if (!w.hecho) { w.hecho = true; var ps = []; var lp = IGJ_SRV.getCurrentServer().m_6846_().m_11314_(); var A = Java.type("noppes.npcs.api.NpcAPI").Instance();
                for (var z = 0; z < lp.size(); z++) if (w.js["" + lp.get(z).m_6302_()] && lp.get(z).m_9236_() === w.e.m_9236_() && lp.get(z).m_20280_(w.e) < 6400) ps.push(A.getIEntity(lp.get(z)));
                igjJefeCaido(w.e, w.id, ps); w.fin = IGJ_SYS.currentTimeMillis(); }
            else if (w.id == "furnace_open:sukuna") igjBotinRey(w.e);
            if (w.fin && IGJ_SYS.currentTimeMillis() - w.fin > 8000) delete IGJ_V[k];
        } else if (r != null) delete IGJ_V[k];
    }
}

// ---------- conversaciones ----------
var IGJ_VOZ = {
    qifrey: "La sombra de §bQifrey§7 se despega del suelo con mucha educación. Antes de entrar en el libro, intenta leer la última página.",
    mildr: "La sombra de §6Mildr§7 no deja de mover los labios. Reza. Pero no al Dios que tú crees.",
    cassian: "La sombra de §bCassian§7 bosteza, tropieza y pide perdón. Lleva cuatro noches sin dormir, y se nota.",
    gojo: "La sombra de §bGojō§7 es finísima, casi un hilo. Sale corriendo hacia el libro, encantada de que alguien la vea.",
    toji: "La sombra de §8Toji§7 es enorme y no hace ruido. Se te queda mirando. Extiende la mano: quiere cobrar por adelantado.",
    yuji: "La sombra de §cYuji§7 tiene cuatro brazos. Dos te saludan. Los otros dos los sujeta con todas sus fuerzas.",
    "todo lo ve": "§5Aquel que Todo lo Ve§7 no tiene sombra. Tardas en entenderlo: es ella la que te está hablando."
};
function interact(e) {
    try {
        var p = e.player;
        if (e.type == 1 && e.target && e.target.getType() == 2) {
            var q = igjActiva(p); if (q < 0) return;
            var n = igjNorm(e.target.getName()), os = IGJ_CONF[q];
            for (var i = 0; i < os.length; i++) if (os[i].t == "habla" && n.indexOf(os[i].npc) >= 0 && igjFija(p, q, os[i], 1)) {
                p.message("§5✒ §7" + IGJ_VOZ[os[i].npc]);
                igjRun("execute at " + p.getName() + " run particle minecraft:squid_ink ~ ~0.6 ~ 0.8 0.3 0.8 0.03 40 normal @a");
                igjRun("execute at " + p.getName() + " run playsound minecraft:entity.squid.squirt master " + p.getName() + " ~ ~ ~ 0.7 0.5");
            }
            return;
        }
        var it = p.getMainhandItem(); if (!it || it.isEmpty() || ("" + it.getName()) != "minecraft:paper") return;
        var t = it.getMCItemStack().m_41783_(); if (t == null || !t.m_128441_("sl_iguin_pag")) return;
        e.setCanceled(true); igjPagina(p, "" + t.m_128461_("sl_iguin_pag"));
    } catch (x) { igjLog("interact: " + x); }
}

// ---------- Paginas Selladas ----------
function igjEnCiudad(x, z, l) { return igjDim(l) == "minecraft:overworld" && x >= 400 && x <= 1060 && z >= -500 && z <= 520; }
function igjPagina(p, g) {
    var td = p.getTempdata(), ah = IGJ_SYS.currentTimeMillis();
    if (td.has("igj_pt") && ah - Number(td.get("igj_pt")) < 1500) return; td.put("igj_pt", ah);
    var G = IGJ_G[g], no = function (m) { p.message("§5✒ §7" + m); }; if (!G) return;
    var q = igjActiva(p), o = null;
    if (q >= 0 && IGJ_PAG[q] == g) for (var i = 0; i < IGJ_CONF[q].length; i++) if (IGJ_CONF[q][i].t == "ritual") o = IGJ_CONF[q][i];
    if (!o) return no("La página está en blanco para ti.");
    if (igjObj(p, q, o.k).isCompleted()) return no("La página está vacía. Quien vivía en ella ya descansa.");
    var mp = p.getMCEntity(), l = mp.m_9236_(), d = igjDim(l), x = mp.m_20185_(), y = mp.m_20186_(), z = mp.m_20189_();
    if (igjEnCiudad(x, z, l)) return no("El sello no cede tan cerca de Valdoria. §eAléjate de la ciudad.");
    var hora = Number(l.m_46468_()) % 24000, noche = hora >= 12800 && hora <= 23000, cielo = l.m_45527_(mp.m_20183_());
    if (g == "carcelero") { if (d != "minecraft:the_nether") return no("El Carcelero solo responde donde arde la piedra: §erompe la página en el Nether."); }
    else {
        if (d != "minecraft:overworld") return no("Esta página solo se abre bajo el cielo de Eldoria.");
        if (!cielo) return no("Necesita ver el cielo. §eSal a un lugar abierto.");
        if (g == "doncella") { if (y < 110) return no("La Doncella solo baja cerca del cielo. §eSube a una altura de 110 o más. §7(Estás a " + Math.floor(y) + ")"); }
        else if (!noche) return no("La tinta duerme de día. §eVuelve cuando sea de noche.");
        if (g == "bestia" && Math.sqrt((x - 720) * (x - 720) + (z - 150) * (z - 150)) < 1000) return no("La Bestia huele la ciudad y no sale. §eAléjate más de mil bloques de Valdoria.");
    }
    if (td.has("igj_cd") && ah - Number(td.get("igj_cd")) < 60000) return no("La página aún humea. Espera §e" + Math.ceil((60000 - (ah - Number(td.get("igj_cd")))) / 1000) + " s§7.");
    for (var u in IGJ_F) { var f = IGJ_F[u]; if (f.dim == d && Math.abs(f.x - x) < 80 && Math.abs(f.z - z) < 80) return no("Ya hay un guardián despierto aquí cerca. Los libros, de uno en uno."); }
    // restos de un combate anterior (reinicio del servidor)
    var viejos = l.m_45976_(IGJ_LIV, mp.m_20191_().m_82377_(80, 60, 80));
    for (var i = 0; i < viejos.size(); i++) { var tv = viejos.get(i).m_19880_(); if (tv.contains("iguin_guardian") || tv.contains("iguin_siervo")) viejos.get(i).m_146870_(); }
    var ent = igjCrea(l, G.id, x, y, z, mp.m_146908_(), 8);
    if (!ent) return no("No hay sitio para lo que duerme aquí dentro. §eBusca un lugar más amplio y llano.");
    td.put("igj_cd", ah);
    var u2 = "" + ent.m_20148_(), n = igjCerca(l, x, y, z, 48).length || 1, vida = Math.round(G.v * (1 + 0.6 * (n - 1)));
    ent.m_20049_("iguin_guardian"); ent.m_21530_();
    igjRun("data merge entity " + u2 + " {CustomName:'{\"text\":\"" + G.n + "\",\"color\":\"dark_purple\",\"bold\":true}',CustomNameVisible:1b,DeathLootTable:\"minecraft:empty\",HandDropChances:[0f,0f],ArmorDropChances:[0f,0f,0f,0f],PersistenceRequired:1b}");
    igjAtrib(ent, IGJ_ATT.f_22276_, vida); igjAtrib(ent, IGJ_ATT.f_22281_, G.atk);
    igjRun("attribute " + u2 + " minecraft:generic.follow_range base set 48");
    ent.m_21153_(ent.m_21233_());
    try { if (ent.m_6710_) ent.m_6710_(mp); } catch (x) { }
    var F = IGJ_F[u2] = { u: u2, g: g, q: q, e: ent, dim: d, x: x, y: y, z: z, l: l, max: ent.m_21233_(), sellos: [0.75, 0.5, 0.25], siervos: null, t0: ah, vivo: ah, ult: 0, marca: ah + 6000, marcas: [], n: n, ven: 0, vend: 0, bar: "sexyland:ig_" + u2.substring(0, 8), santo: 0 };
    igjRun('bossbar add ' + F.bar + ' {"text":"' + G.n + '","color":"dark_purple","bold":true}');
    igjRun("bossbar set " + F.bar + " max 1000"); igjRun("bossbar set " + F.bar + " value 1000"); igjRun("bossbar set " + F.bar + " color " + G.col); igjRun("bossbar set " + F.bar + " style notched_20");
    igjEn(F, "playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.6 0.6"); igjEn(F, "particle minecraft:squid_ink ~ ~1.2 ~ 1.4 1.6 1.4 0.05 220 force");
    igjEn(F, "stopsound @a[distance=..64] record"); igjEn(F, "playsound sexyland:" + (g == "carcelero" ? "arena.rey_de_la_montana" : g == "bestia" ? "arena.furia_del_coloso" : g == "doncella" ? "arena.cabalgata_valquirias" : "arena.tambores_de_guerra") + " record @a[distance=..64] ~ ~ ~ 1.5 1");
    igjEn(F, "title @a[distance=..64] times 10 50 15"); igjEn(F, 'title @a[distance=..64] subtitle {"text":"La página se abre","color":"gray","italic":true}'); igjEn(F, 'title @a[distance=..64] title {"text":"' + G.n + '","color":"dark_purple","bold":true}');
    igjLog(p.getName() + " invoca a " + G.n + " vida " + F.max + " en " + Math.floor(x) + "," + Math.floor(y) + "," + Math.floor(z));
}
// fija el valor FINAL del atributo: otros mods multiplican la vida y el dano de las criaturas al aparecer
function igjAtrib(ent, at, val) {
    var a = ent.m_21051_(at); if (a == null) return;
    a.m_22100_(val); var f = a.m_22135_(); if (f > 0 && Math.abs(f - val) > 0.5) a.m_22100_(val * val / f);
}
function igjCrea(l, id, x, y, z, yaw, dist) {
    var tp = IGJ_REG.ENTITY_TYPES.getValue(new (Java.type("net.minecraft.resources.ResourceLocation"))(id)), ent = tp.m_20615_(l); if (ent == null) return null;
    var a0 = yaw * Math.PI / 180;
    for (var r = dist; r >= 3; r -= 2.5) for (var k = 0; k < 8; k++) for (var h = 0; h < 11; h++) {
        var a = a0 + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * Math.PI / 4, dy = (h % 2 ? 1 : -1) * Math.ceil(h / 2);
        var bx = Math.floor(x - Math.sin(a) * r) + 0.5, bz = Math.floor(z + Math.cos(a) * r) + 0.5, by = Math.floor(y) + dy;
        ent.m_7678_(bx, by, bz, yaw + 180, 0);
        var bajo = new IGJ_BP(Math.floor(bx), by - 1, Math.floor(bz));
        if (!l.m_8055_(bajo).m_60804_(l, bajo) || !l.m_45756_(ent, ent.m_20191_())) continue;
        try { Java.type("net.minecraftforge.event.ForgeEventFactory").onFinalizeSpawn(ent, l, l.m_6436_(ent.m_20183_()), Java.type("net.minecraft.world.entity.MobSpawnType").valueOf("MOB_SUMMONED"), null, null); } catch (x) { igjLog("finalize " + id + ": " + x); }
        return l.m_7967_(ent) ? ent : null;
    }
    return null;
}
function igjEn(F, c) { return igjRun("execute in " + F.dim + " positioned " + F.x.toFixed(2) + " " + F.y.toFixed(2) + " " + F.z.toFixed(2) + " run " + c); }
function igjCerca(l, x, y, z, r) {
    var out = [], ps = l.m_6907_();
    for (var i = 0; i < ps.size(); i++) { var o = ps.get(i), dx = o.m_20185_() - x, dy = o.m_20186_() - y, dz = o.m_20189_() - z; if (o.m_6084_() && !o.m_5833_() && dx * dx + dy * dy + dz * dz <= r * r) out.push(o); }
    return out;
}
function igjQuita(F, motivo) {
    igjRun("bossbar remove " + F.bar); delete IGJ_F[F.u];
    if (F.siervos) for (var i = 0; i < F.siervos.length; i++) try { F.siervos[i].m_146870_(); } catch (x) { }
    if (motivo) { try { F.e.m_146870_(); } catch (x) { } igjLog("combate " + F.g + " cancelado: " + motivo); }
}
function igjDanar(o, F, frac, tipo) { igjRun("damage " + o.m_6302_() + " " + (o.m_21233_() * frac).toFixed(1) + " " + tipo); }

function igjCombate(F, ah) {
    var G = IGJ_G[F.g], e = F.e, r = e.m_146911_();
    F.ult = ah;
    if (r != null && ("" + r) != "KILLED") { var re = F.l.m_8791_(IGJ_UUID.fromString(F.u)); if (re != null) { F.e = e = re; r = null; } else { if (ah - F.vivo > 30000) igjQuita(F, "guardián descargado"); return; } }
    if (e.m_21224_() || r != null) return igjVictoria(F, G);
    F.x = e.m_20185_(); F.y = e.m_20186_(); F.z = e.m_20189_();
    var ps = igjCerca(F.l, F.x, F.y, F.z, 64);
    if (ps.length) F.vivo = ah;
    else if (ah - F.vivo > 25000) { igjQuita(F, "sin jugadores"); return; }
    if (ah - F.t0 > 1800000) { igjQuita(F, "tiempo agotado"); return; }
    var h = e.m_21223_() / F.max;
    igjRun("bossbar set " + F.bar + " value " + Math.max(1, Math.round(h * 1000)));
    igjEn(F, "bossbar set " + F.bar + " players @a[distance=..64]");
    // sellos: invoca siervos y es invulnerable hasta que caen
    if (F.siervos) {
        var viv = 0; for (var i = 0; i < F.siervos.length; i++) if (F.siervos[i].m_6084_() && F.siervos[i].m_146911_() == null) viv++;
        if (viv == 0 || ah - F.tsello > 75000) {
            for (var i = 0; i < F.siervos.length; i++) if (F.siervos[i].m_6084_()) F.siervos[i].m_146870_();
            F.siervos = null; igjRun("effect clear " + F.u + " minecraft:resistance");
            igjEn(F, "playsound minecraft:block.glass.break hostile @a[distance=..48] ~ ~ ~ 1.4 0.5"); igjEn(F, "particle minecraft:enchanted_hit ~ ~1.4 ~ 1 1 1 0.6 120 force");
            igjEn(F, 'title @a[distance=..64] actionbar {"text":"¡El sello se rompe! ¡Ahora!","color":"gold","bold":true}');
        } else {
            igjEn(F, "particle minecraft:witch ~ ~1.4 ~ 0.9 1.2 0.9 0.02 22 force");
            igjEn(F, 'title @a[distance=..64] actionbar ["",{"text":"Sellado: borra a sus siervos (' + viv + ')","color":"light_purple","bold":true}]');
        }
    } else if (F.sellos.length && h <= F.sellos[0]) {
        F.sellos.shift(); F.siervos = []; F.tsello = ah;
        var c = Math.min(12, G.sc + (ps.length - 1) * 2);
        for (var i = 0; i < c; i++) {
            var s = igjCrea(F.l, G.s, F.x, F.y, F.z, 360 * i / c, 5.5); if (!s) continue;
            var su = "" + s.m_20148_(); s.m_20049_("iguin_siervo"); s.m_21530_();
            igjRun("data merge entity " + su + " {CustomName:'{\"text\":\"" + G.sn + "\",\"color\":\"gray\"}',DeathLootTable:\"minecraft:empty\",HandDropChances:[0f,0f],ArmorDropChances:[0f,0f,0f,0f]}");
            igjAtrib(s, IGJ_ATT.f_22276_, G.sv); s.m_21153_(s.m_21233_());
            igjRun("effect give " + su + " minecraft:glowing 90 0 true"); if (ps.length) try { s.m_6710_(ps[i % ps.length]); } catch (x) { }
            F.siervos.push(s);
        }
        igjEn(F, "playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..48] ~ ~ ~ 1.6 0.6");
        if (!F.siervos.length) F.siervos = null; else igjRun("effect give " + F.u + " minecraft:resistance 90 4 true");
    }
    // trazos bajo los pies: aviso 1,5 s y golpe
    if (F.marcas.length && ah >= F.golpe) {
        var hit = {};
        for (var i = 0; i < F.marcas.length; i++) { var m = F.marcas[i];
            igjRun("execute in " + F.dim + " positioned " + m[0] + " " + m[1] + " " + m[2] + " run particle minecraft:sweep_attack ~ ~0.8 ~ 1.4 0.5 1.4 0 14 force");
            igjRun("execute in " + F.dim + " positioned " + m[0] + " " + m[1] + " " + m[2] + " run particle minecraft:crimson_spore ~ ~0.6 ~ 1.4 0.8 1.4 0.1 60 force");
            for (var j = 0; j < ps.length; j++) { var o = ps[j], dx = o.m_20185_() - m[0], dz = o.m_20189_() - m[2], dy = o.m_20186_() - m[1]; if (dx * dx + dz * dz <= 9 && dy > -2 && dy < 4) hit["" + o.m_6302_()] = o; }
        }
        igjEn(F, "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..48] ~ ~ ~ 1.6 0.5");
        for (var k in hit) igjDanar(hit[k], F, G.dano, "minecraft:magic");
        F.marcas = []; F.marca = ah + G.cada;
    } else if (!F.marcas.length && ah >= F.marca && ps.length && !F.santo) {
        for (var j = 0; j < Math.min(ps.length, 4); j++) { var o = ps[j]; if (o.m_20280_(e) > 1600) continue;
            for (var i = 0; i < G.marca; i++) { var a = Math.random() * 6.283, ra = i ? 4.5 : 0; F.marcas.push([(o.m_20185_() + Math.cos(a) * ra).toFixed(2), (o.m_20186_() + 0.1).toFixed(2), (o.m_20189_() + Math.sin(a) * ra).toFixed(2)]); }
            igjRun("playsound minecraft:block.respawn_anchor.charge hostile " + o.m_6302_() + " " + o.m_20185_() + " " + o.m_20186_() + " " + o.m_20189_() + " 1 0.6");
            igjRun('title ' + o.m_6302_() + ' actionbar {"text":"¡La tinta se cierra bajo tus pies! ¡Muévete!","color":"red","bold":true}');
        }
        F.golpe = ah + 1500;
    }
    for (var i = 0; i < F.marcas.length; i++) for (var a = 0; a < 6.28; a += 0.52) {
        igjRun("execute in " + F.dim + " run particle minecraft:dust 0.45 0 0.6 1.6 " + (Number(F.marcas[i][0]) + Math.cos(a) * 3).toFixed(2) + " " + F.marcas[i][1] + " " + (Number(F.marcas[i][2]) + Math.sin(a) * 3).toFixed(2) + " 0.05 0.1 0.05 0 2 force");
    }
    // santuario: hay que estar a menos de 9 bloques del Carcelero cuando suena la segunda campana
    if (G.santuario && !F.siervos) {
        if (!F.santo && ah > (F.sprox || (F.sprox = F.t0 + 25000)) && !F.marcas.length) {
            F.santo = ah + 4500; igjEn(F, "playsound minecraft:block.bell.resonate hostile @a[distance=..64] ~ ~ ~ 2 0.5"); igjEn(F, 'title @a[distance=..64] title {"text":"SANTUARIO","color":"dark_red","bold":true}'); igjEn(F, 'title @a[distance=..64] subtitle {"text":"¡Corre hacia el Carcelero!","color":"red"}');
        } else if (F.santo) {
            for (var a = 0; a < 6.28; a += 0.35) igjEn(F, "particle minecraft:soul_fire_flame ~" + (Math.cos(a) * 9).toFixed(2) + " ~0.4 ~" + (Math.sin(a) * 9).toFixed(2) + " 0 0.3 0 0.01 2 force");
            if (ah >= F.santo) {
                igjEn(F, "playsound minecraft:block.bell.use hostile @a[distance=..64] ~ ~ ~ 2 0.5"); igjEn(F, "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..64] ~ ~ ~ 2 0.4"); igjEn(F, "particle minecraft:sweep_attack ~ ~1.5 ~ 12 2 12 0 120 force");
                for (var j = 0; j < ps.length; j++) if (ps[j].m_20280_(e) > 90) igjDanar(ps[j], F, 0.45, "minecraft:magic");
                F.santo = 0; F.sprox = ah + 28000; F.marca = Math.max(F.marca, ah + 3000);
            }
        }
    }
}
function igjVictoria(F, G) {
    var A = Java.type("noppes.npcs.api.NpcAPI").Instance(), ps = igjCerca(F.l, F.x, F.y, F.z, 72), nm = [];
    igjQuita(F, null);
    for (var i = 0; i < ps.length; i++) {
        var p = A.getIEntity(ps[i]), q = igjActiva(p); if (q < 0 || IGJ_PAG[q] != F.g) continue;
        for (var j = 0; j < IGJ_CONF[q].length; j++) if (IGJ_CONF[q][j].t == "ritual" && igjFija(p, q, IGJ_CONF[q][j], 1)) {
            nm.push("" + p.getName()); igjRun('clear ' + p.getName() + ' minecraft:paper{sl_iguin_pag:"' + F.g + '"}');
            p.message("§5✒ §7La página se cierra. " + G.n + " por fin descansa. §5Vuelve con Iguin cuando termines el capítulo.");
        }
    }
    igjEn(F, "stopsound @a[distance=..72] record"); igjEn(F, "playsound sexyland:arena.victoria record @a[distance=..72] ~ ~ ~ 1.5 1");
    igjEn(F, "particle minecraft:enchant ~ ~1.5 ~ 1.5 1.5 1.5 1 400 force"); igjEn(F, "particle minecraft:squid_ink ~ ~1 ~ 1 1 1 0.2 200 force");
    igjEn(F, "title @a[distance=..72] times 10 60 20"); igjEn(F, 'title @a[distance=..72] subtitle {"text":"' + G.n + '","color":"gray","italic":true}'); igjEn(F, 'title @a[distance=..72] title {"text":"Página cerrada","color":"gold","bold":true}');
    igjLog("victoria contra " + F.g + ": " + nm.join(","));
}

// tope de dano por segundo, sello y adaptacion de los guardianes; y deteccion de la magia del Rey
function damagedEntity(e) {
    try {
        if (!e.target) return;
        var t = e.target.getMCEntity(), ds = e.damageSource ? e.damageSource.getMCDamageSource() : null;
        if (ds != null && igjEsMagiaRey(ds)) e.player.getTempdata().put("igj_magia", "" + t.m_20148_()); else e.player.getTempdata().remove("igj_magia");
        var F = IGJ_F["" + t.m_20148_()]; if (!F) return;
        var G = IGJ_G[F.g], ah = IGJ_SYS.currentTimeMillis();
        if (F.siervos) { e.damage = 0; e.setCanceled(true); return; }
        var d = e.damage;
        if (G.adapta && ds != null) {
            var k = "" + ds.m_19385_(); try { if (ds.spell) k = "" + ds.spell().getSpellId(); } catch (x) { }
            if (ah - (F.ka || 0) > 350 || F.kk != k) { F.ka = ah; if (F.kk == k) F.kn++; else { F.kk = k; F.kn = 1; } }
            if (F.kn > 3) { d *= 0.2; if (!F.kav || ah - F.kav > 5000) { F.kav = ah; igjEn(F, "playsound minecraft:block.anvil.land hostile @a[distance=..48] ~ ~ ~ 0.7 0.5"); igjEn(F, 'title @a[distance=..64] actionbar {"text":"La rueda gira: se ha adaptado. ¡Cambia de ataque!","color":"yellow","bold":true}'); } }
        }
        if (ah - F.ven > 1000) { F.ven = ah; F.vend = 0; }
        var tope = F.max * G.tope * Math.min(2, 1 + 0.25 * (F.n - 1)) - F.vend;
        d = Math.max(0, Math.min(d, tope)); F.vend += d; e.damage = d;
    } catch (x) { igjLog("dano: " + x); }
}

// ---------- premios y equipo de cada capitulo ----------
function questStart(e) {
    try {
        var q = e.quest.getId(), p = e.player; if (q < 134 || q > IGJ_ULT) return;
        p.getTempdata().put("igj_da", q);   // se entrega en el siguiente tick (la mision aun no esta activa)
    } catch (x) { igjLog("questStart: " + x); }
}
function questTurnIn(e) { try { var q = e.quest.getId(); if (q >= 134 && q <= IGJ_ULT) e.player.getTempdata().remove("sl_pw_ok"); } catch (x) { } }

// ---------- susurros pendientes ----------
var IGJ_SUS = {"Last_Chances": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Chist, SirCalus. No desenvaines: solo soy una voz entre dos páginas.\n\n", "color": "light_purple", "italic": true}, {"text": "   Mi casa fue nido antes que torre,\n", "color": "gold", "italic": true}, {"text": "   y su piedra aún respira aunque nadie la despierte.\n", "color": "gold", "italic": true}, {"text": "   La rodea el agua, que no puede apagarla.\n", "color": "gold", "italic": true}, {"text": "   Los que duermen arriba me buscan por todo el reino\n", "color": "gold", "italic": true}, {"text": "   y cada mañana me dan los buenos días.\n", "color": "gold", "italic": true}, {"text": "\nTú que cortas la magia: ¿sabes dónde se amontona tanta que ya nadie repara en una bruja más?", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Ushio84": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Ushio, querida. Esto no es un poema, así que puedes respirar.\n\n", "color": "light_purple", "italic": true}, {"text": "   Vivo entre mil voces y reina el silencio.\n", "color": "gold", "italic": true}, {"text": "   Tengo hojas y no soy bosque; tengo lomos y no soy rebaño.\n", "color": "gold", "italic": true}, {"text": "   Por mi ventana solo se ve mar.\n", "color": "gold", "italic": true}, {"text": "   Bajo mis pies hubo alas más grandes que tu casa,\n", "color": "gold", "italic": true}, {"text": "   y sobre mi cabeza hombres que cobran por dejar soñar.\n", "color": "gold", "italic": true}, {"text": "\nUna elfa sabe leer un bosque. Veamos si encuentra el único cuyas hojas no caen en otoño.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Pinki_28": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«¡Pinki! Baja la voz. Bueno, no has dicho nada. Bájala igual.\n\n", "color": "light_purple", "italic": true}, {"text": "   Te piden un papel para entrar en mi casa,\n", "color": "gold", "italic": true}, {"text": "   y mi casa está hecha de papel.\n", "color": "gold", "italic": true}, {"text": "   Sal de la Catedral y camina hacia donde nunca da el sol,\n", "color": "gold", "italic": true}, {"text": "   hasta que se te acabe la tierra y te sobre el agua.\n", "color": "gold", "italic": true}, {"text": "   ¿Ves la roca negra? Ahora cuenta escaleras, no permisos.\n", "color": "gold", "italic": true}, {"text": "\nEllos guardan la puerta. Yo guardo los libros. Adivina quién manda.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "RZ_Vergil3": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Agente Kennedy. Informe confidencial. Queme esto después de leerlo. O no, me da pena el papel.\n\n", "color": "light_purple", "italic": true}, {"text": "   Sospechosa: sombrero ancho, un solo ojo, ninguna cara.\n", "color": "gold", "italic": true}, {"text": "   Última posición: una isla con una sola torre y demasiados magos.\n", "color": "gold", "italic": true}, {"text": "   Coartada: ordena los estantes.\n", "color": "gold", "italic": true}, {"text": "   Testigos: todos. La saludan a diario.\n", "color": "gold", "italic": true}, {"text": "   Punto débil: no sabe irse sin terminar el capítulo.\n", "color": "gold", "italic": true}, {"text": "\nEl lugar más seguro para una fugitiva es la comisaría, Leon. ¿Cuál es la comisaría de los magos?", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Roda33": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Gran Maestre. Disculpe la intromisión; no he encontrado el impreso correspondiente.\n\n", "color": "light_purple", "italic": true}, {"text": "   Usted firma permisos para la espada.\n", "color": "gold", "italic": true}, {"text": "   Otros, al norte, los firman para el milagro.\n", "color": "gold", "italic": true}, {"text": "   Entre su mesa y la de ellos hay un mar y mucho orgullo.\n", "color": "gold", "italic": true}, {"text": "   Yo estoy sentada en la de ellos, dos pisos por debajo del orgullo,\n", "color": "gold", "italic": true}, {"text": "   donde se guarda todo lo que archivan para no leerlo.\n", "color": "gold", "italic": true}, {"text": "\nVenga con curiosidad o venga con grilletes. Pero límpiese las botas: hay alfombra.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "SenpaiAlchemist": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Mi señor Alaric. Sé que ya lo sabe. Hágame el favor de fingir.\n\n", "color": "light_purple", "italic": true}, {"text": "   Donde el dragón enfrió su sangre y la llamaron cimiento,\n", "color": "gold", "italic": true}, {"text": "   donde se mide el cielo por no atreverse a mirarlo,\n", "color": "gold", "italic": true}, {"text": "   hay una sala en la que todos callan\n", "color": "gold", "italic": true}, {"text": "   y un solo libro que mastica.\n", "color": "gold", "italic": true}, {"text": "   Yo soy la que le tapa la boca.\n", "color": "gold", "italic": true}, {"text": "\nLos dioses de los cuentos siempre lo saben todo. Y siempre, siempre, bajan a comprobarlo.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "JawiKunFF": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Jawi Roble. Un pajarito de papel me ha dicho que tienes la cabeza dura. Es un cumplido.\n\n", "color": "light_purple", "italic": true}, {"text": "   Tus parientes cayeron en el bosque,\n", "color": "gold", "italic": true}, {"text": "   los hicieron finos, los hicieron blancos,\n", "color": "gold", "italic": true}, {"text": "   y los trajeron en barco a una roca donde no crece un árbol.\n", "color": "gold", "italic": true}, {"text": "   Aquí están todos, de pie, muy apretados,\n", "color": "gold", "italic": true}, {"text": "   contando historias a quien los abre.\n", "color": "gold", "italic": true}, {"text": "\nVen a verlos. Pregunta por los magos de la isla negra y luego no preguntes por mí.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "erVeneCEO": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Valha. No te asustes. Ya sé que no te asustas.\n\n", "color": "light_purple", "italic": true}, {"text": "   Hay un sitio donde nada se pierde del todo,\n", "color": "gold", "italic": true}, {"text": "   porque alguien lo apuntó antes de que se fuera.\n", "color": "gold", "italic": true}, {"text": "   Lo guarda el mar por los cuatro costados\n", "color": "gold", "italic": true}, {"text": "   y lo calienta un fuego que nadie ha encendido.\n", "color": "gold", "italic": true}, {"text": "   Busca la torre que se ve desde lejos y la sala que no visita nadie.\n", "color": "gold", "italic": true}, {"text": "\nSi llevas mucho tiempo buscando una página, empieza por donde viven las páginas.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Maltasar3": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Buzarro. NO toques esta nota. …La has tocado. Perfecto, eres tú.\n\n", "color": "light_purple", "italic": true}, {"text": "   Hay una isla que dice «no pasar».\n", "color": "gold", "italic": true}, {"text": "   Tiene una torre que dice «no subir».\n", "color": "gold", "italic": true}, {"text": "   Tiene una sala que dice «no hablar».\n", "color": "gold", "italic": true}, {"text": "   Tiene un libro que dice «no abrir».\n", "color": "gold", "italic": true}, {"text": "   Yo estoy al lado del libro, guardándote el sitio.\n", "color": "gold", "italic": true}, {"text": "\nPista para impacientes: moja los pies hacia el norte y sigue el olor a dragón chamuscado.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "nanogallego": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Kael Draven. Qué nombre tan de portada. Dame un momento, que lo apunto.\n\n", "color": "light_purple", "italic": true}, {"text": "   Soy vendedora y no tengo tienda.\n", "color": "gold", "italic": true}, {"text": "   Soy prófuga y no me escondo.\n", "color": "gold", "italic": true}, {"text": "   Mi escaparate tiene quinientos lomos y ninguna silla libre,\n", "color": "gold", "italic": true}, {"text": "   y el dueño del local, que mide las estrellas,\n", "color": "gold", "italic": true}, {"text": "   me mandó callar sin preguntarme el nombre.\n", "color": "gold", "italic": true}, {"text": "\nAl norte de los rezos, en mitad del agua, sobre piedra de dragón. Ya casi te lo he dicho. Qué vergüenza.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Last_Chances#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«SirCalus, ¿sigues dando vueltas? Tienes la luz muy larga y la vista muy corta. Te acerco el candil.\n\n", "color": "light_purple", "italic": true}, {"text": "   Ponte de espaldas a la Catedral y mira al norte.\n", "color": "gold", "italic": true}, {"text": "   Donde se acaba la tierra empieza el agua,\n", "color": "gold", "italic": true}, {"text": "   y donde el agua se cansa hay una torre negra.\n", "color": "gold", "italic": true}, {"text": "   Allí vive el que reparte licencias.\n", "color": "gold", "italic": true}, {"text": "   Yo estoy donde él guarda lo que no quiere que leas.\n", "color": "gold", "italic": true}, {"text": "\nThorne arriba, los libros en medio y yo entre los libros. No hagas ruido al entrar: se despiertan.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Ushio84#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Ushio, querida, el primero era para presumir. Este es para que llegues.\n\n", "color": "light_purple", "italic": true}, {"text": "   Mi bosque de papel crece dentro de una torre,\n", "color": "gold", "italic": true}, {"text": "   la torre crece sobre una roca,\n", "color": "gold", "italic": true}, {"text": "   la roca crece en mitad del mar,\n", "color": "gold", "italic": true}, {"text": "   y el mar empieza al norte de Valdoria.\n", "color": "gold", "italic": true}, {"text": "   Su nombre suena a dragón: empieza por Val y no termina en doria.\n", "color": "gold", "italic": true}, {"text": "\nPregunta por la biblioteca. Soy la única que no levanta la vista cuando entras. Es mentira: la levanto.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Pinki_28#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«¡Pinki! Vale, vale, te hago un mapa. Sin dibujos, que luego me acusan de cosas.\n\n", "color": "light_purple", "italic": true}, {"text": "   Uno: sal de Valdoria por el norte, pasada la Catedral.\n", "color": "gold", "italic": true}, {"text": "   Dos: cruza el agua.\n", "color": "gold", "italic": true}, {"text": "   Tres: sube a la torre de los magos, la de la roca negra.\n", "color": "gold", "italic": true}, {"text": "   Cuatro: busca la sala con más libros que personas.\n", "color": "gold", "italic": true}, {"text": "   Cinco: la del sombrero grande soy yo.\n", "color": "gold", "italic": true}, {"text": "\nSi alguien te pide la licencia, dile que vienes a leer. Nunca saben qué contestar a eso.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "RZ_Vergil3#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Agente Kennedy. Ampliación del informe. Se nota que quiere que la encuentren.\n\n", "color": "light_purple", "italic": true}, {"text": "   Lugar: Torre de los magos, isla al norte de la Catedral.\n", "color": "gold", "italic": true}, {"text": "   Acceso: por mar. O por aire, si le sobra estilo.\n", "color": "gold", "italic": true}, {"text": "   Planta: la de la biblioteca.\n", "color": "gold", "italic": true}, {"text": "   Referencia: el Arcano Cassian trabaja a pocos pasos.\n", "color": "gold", "italic": true}, {"text": "   Descripción: sombrero, máscara, un ojo. No dispare al ojo.\n", "color": "gold", "italic": true}, {"text": "\nTraiga la mano lejos de la funda y le prestaré un libro. Es más de lo que ofrecen casi todos.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Roda33#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Gran Maestre, le adjunto las indicaciones por triplicado. Las otras dos copias me las he comido.\n\n", "color": "light_purple", "italic": true}, {"text": "   Parta de su Gremio y deje la Catedral a la espalda.\n", "color": "gold", "italic": true}, {"text": "   Siga al norte hasta que el camino pida barca.\n", "color": "gold", "italic": true}, {"text": "   Verá la Torre donde La Alta Concordia sella y resella.\n", "color": "gold", "italic": true}, {"text": "   No suba al despacho del Canciller: quédese en la biblioteca.\n", "color": "gold", "italic": true}, {"text": "   Mostrador no hay. Vendedora, sí.\n", "color": "gold", "italic": true}, {"text": "\nDígales que viene a consultar un reglamento. Le dejarán solo de inmediato.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "SenpaiAlchemist#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Mi señor Alaric. Segundo acertijo. Ya que finge, finjamos los dos.\n\n", "color": "light_purple", "italic": true}, {"text": "   Al norte de los que le rezan,\n", "color": "gold", "italic": true}, {"text": "   cruzando un mar que le conoce,\n", "color": "gold", "italic": true}, {"text": "   en la torre de Valyria, que mide su cielo,\n", "color": "gold", "italic": true}, {"text": "   hay una biblioteca\n", "color": "gold", "italic": true}, {"text": "   y en ella una bruja que hoy ha barrido por si venía.\n", "color": "gold", "italic": true}, {"text": "\nNo es un acertijo, lo sé. A usted me daba apuro ponérselo difícil.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "JawiKunFF#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Jawi, he consultado con tus parientes de papel. Dicen que te lo diga más claro.\n\n", "color": "light_purple", "italic": true}, {"text": "   De Valdoria, al norte.\n", "color": "gold", "italic": true}, {"text": "   Del norte, al mar.\n", "color": "gold", "italic": true}, {"text": "   Del mar, a la isla de piedra negra.\n", "color": "gold", "italic": true}, {"text": "   De la isla, a la torre de los magos.\n", "color": "gold", "italic": true}, {"text": "   De la torre, a la sala de los libros. De los libros, a mí.\n", "color": "gold", "italic": true}, {"text": "\nSeis pasos. Un roble tarda más, pero un roble no tiene barca.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "erVeneCEO#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Valha, no me gusta hacer esperar a quien ya ha esperado bastante.\n\n", "color": "light_purple", "italic": true}, {"text": "   Camina hasta la Catedral y no entres.\n", "color": "gold", "italic": true}, {"text": "   Sigue al norte, hasta oír las olas.\n", "color": "gold", "italic": true}, {"text": "   La torre que se ve sola en el agua es la de Valyria.\n", "color": "gold", "italic": true}, {"text": "   Dentro hay una biblioteca con las luces encendidas.\n", "color": "gold", "italic": true}, {"text": "   Las he dejado encendidas yo.\n", "color": "gold", "italic": true}, {"text": "\nVen cuando quieras. Una página en blanco no caduca.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "Maltasar3#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Buzarro. Lo estás buscando en una taberna, ¿a que sí? No estoy en una taberna.\n\n", "color": "light_purple", "italic": true}, {"text": "   Mira al norte. El otro norte.\n", "color": "gold", "italic": true}, {"text": "   ¿Ves agua? Crúzala. No te la bebas.\n", "color": "gold", "italic": true}, {"text": "   ¿Ves una torre negra llena de magos serios? Entra.\n", "color": "gold", "italic": true}, {"text": "   ¿Ves libros? Muchos. No los lamas.\n", "color": "gold", "italic": true}, {"text": "   ¿Ves un sombrero enorme? Hola.\n", "color": "gold", "italic": true}, {"text": "\nSe llama Torre de Valyria. Ya está, ya lo he dicho. Contigo no hay suspense posible.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}], "nanogallego#2": ["", {"text": "\n✒ ", "color": "dark_purple"}, {"text": "Una voz de mujer te susurra al oído. Huele a tinta.\n", "color": "dark_gray", "italic": true}, {"text": "«Kael Draven, un buen protagonista siempre recibe una segunda pista.\n\n", "color": "light_purple", "italic": true}, {"text": "   El dueño del local es el Gran Canciller Thorne.\n", "color": "gold", "italic": true}, {"text": "   El local es una torre en una isla.\n", "color": "gold", "italic": true}, {"text": "   La isla queda al norte de Valdoria, tras la Catedral.\n", "color": "gold", "italic": true}, {"text": "   La sala es la única en la que nadie habla.\n", "color": "gold", "italic": true}, {"text": "   La vendedora es la que sonríe sin cara.\n", "color": "gold", "italic": true}, {"text": "\nAhora ya solo te falta el capítulo en el que apareces tú.", "color": "light_purple", "italic": true}, {"text": "»\n", "color": "light_purple"}, {"text": "                              — I.\n", "color": "dark_purple", "bold": true}]};
function igjSusurro(p) {
    var nm = "" + p.getName(), sd = p.getStoreddata(), n = !sd.has("igj_susurro1") ? 1 : !sd.has("igj_susurro2") ? 2 : 0; if (!n) return;
    var l = IGJ_SUS[n == 1 ? nm : nm + "#2"]; if (!l) return;
    var td = p.getTempdata(), t = IGJ_SYS.currentTimeMillis(); if (!td.has("igj_st")) { td.put("igj_st", t); return; } if (t - Number(td.get("igj_st")) < (n == 1 ? 12000 : 20000)) return;
    td.put("igj_st", t); sd.put("igj_susurro" + n, 1);
    igjRun("execute as " + nm + " at @s run playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1 0.6"); igjRun("execute as " + nm + " at @s run playsound minecraft:block.amethyst_block.chime master @s ~ ~ ~ 0.8 0.5");
    igjRun("execute as " + nm + " at @s run particle minecraft:enchant ~ ~1.6 ~ 0.8 0.6 0.8 0.6 80 normal @s");
    igjRun("tellraw " + nm + " " + JSON.stringify(l)); igjLog("acertijo " + n + " entregado a " + nm);
}

function tick(e) {
    try {
        var p = e.player, ah = IGJ_SYS.currentTimeMillis(), mp = p.getMCEntity(), l = mp.m_9236_();
        for (var u in IGJ_F) { var F = IGJ_F[u]; if (ah - F.ult >= 400 && (F.l === l || ah - F.vivo > 20000)) try { igjCombate(F, ah); } catch (x) { igjLog("combate: " + x); F.err = (F.err || 0) + 1; if (F.err > 20) igjQuita(F, "errores"); } }
        var td = p.getTempdata();
        if (td.has("igj_da")) { var q0 = Number(td.get("igj_da")); td.remove("igj_da"); if (p.hasActiveQuest(q0)) { if (IGJ_PAG[q0]) igjFn(p, "pagina_" + IGJ_PAG[q0]); if (q0 == IGJ_ULT) { p.getStoreddata().put("ign_bolsa", ah); igjFn(p, "bolsa"); } } }
        if (td.has("igj_t") && ah - Number(td.get("igj_t")) < 900) return; td.put("igj_t", ah);
        igjSusurro(p);
        // el mod suelta pergaminos por acumular bajas o lanzamientos: aqui solo se consiguen con Iguin
        var pd = mp.getPersistentData(); if (pd.m_128441_("furnace_open.bloodKills")) pd.m_128473_("furnace_open.bloodKills"); if (pd.m_128441_("furnace_open.jieKills")) pd.m_128473_("furnace_open.jieKills"); if (pd.m_128441_("furnace_open.slashCasts")) pd.m_128473_("furnace_open.slashCasts");
        var q = igjActiva(p); if (q < 0) return;
        var os = IGJ_CONF[q];
        for (var i = 0; i < os.length; i++) {
            var o = os[i];
            if (o.t == "doma") { var m = pd.m_128469_("furnace_open.tenShadows").m_128451_("Known"), c = 0; for (var b = 1; b < 10; b++) if (m & (1 << b)) c++; if (c > 0) igjFija(p, q, o, c); }
            else if (o.t == "jefes") igjVigilaJefes(p, q, o.ids);
            else if (o.t == "sukuna") igjVigilaJefes(p, q, ["furnace_open:sukuna"]);
        }
    } catch (x) { igjLog("tick: " + x); }
}
// Lo que el propio mod entregue a un lector (dedo escupido con el Destello Negro, etc.) queda marcado para que los cofres no lo retiren
function pickUp(e) {
    try {
        var st = e.item.getMCItemStack(); if (st == null || st.m_41619_()) return;
        var id = "" + IGJ_REG.ITEMS.getKey(st.m_41720_()), t = st.m_41783_(), ts = t ? "" + t : "";
        if (ts.indexOf("sl_mision") >= 0) return;
        if (id.indexOf("furnace_open:") == 0 || ts.indexOf('"furnace_open:') >= 0) st.m_41784_().m_128379_("sl_mision", true);
    } catch (x) { igjLog("pickUp: " + x); }
}
