// SexyLand: Yami Sukehiro. Marca al jugador en sl_yami (0 si no tiene) antes de elegir su dialogo personal.
function interact(e) {
    try { e.npc.executeCommand('scoreboard players add ' + e.player.getName() + ' sl_yami 0'); }
    catch (x) { java.lang.System.out.println('[SexyLand yami] ' + x); }
}
