// SexyLand - Pierge, musico: toca musica suave cuando hay jugadores cerca (sin chat)
var __pcd = 0;
function tick(e) {
    try {
        if (__pcd > 0) { __pcd--; return; }
        var n = e.npc, w = n.getWorld();
        var ps = w.getNearbyEntities(n.getPos(), 20, 1);
        if (!ps || ps.length == 0) { __pcd = 10; return; }
        w.playSoundAt(n.getPos(), "minecraft:music.overworld.cherry_grove", 0.55, 1.0);
        try { w.spawnParticle("minecraft:note", n.getX(), n.getY() + 2.2, n.getZ(), 0.4, 0.2, 0.4, 0.5, 4); } catch (x) { }
        __pcd = 420;
    } catch (x) { __pcd = 40; }
}
