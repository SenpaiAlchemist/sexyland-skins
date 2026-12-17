// SexyLand: red de seguridad para entregas a NPC (misiones de objetos con "completar en NPC").
// Si el jugador habla con el NPC que completa una mision y ya tiene todo, y a los 3 s la mision sigue activa
// (porque la ventana de entrega no le salio), se completa en el servidor con el mismo codigo de Custom NPCs.
var __SL_PD = Java.type('noppes.npcs.controllers.data.PlayerData');
var __SL_CL = Java.type('noppes.npcs.controllers.SyncController').class.getClassLoader();
function slBuscarEntrega(pl, nombre) {
    var mp = pl.getMCEntity(); var it = __SL_PD.get(mp).questData.activeQuests.values().iterator();
    while (it.hasNext()) { var d = it.next(), q = d.quest;
        if (('' + q.completion) == 'Npc' && ('' + q.completerNpc) == nombre && q.questInterface.isCompleted(mp)) return q.id; }
    return -1;
}
function slEntregar(pl, id) {
    var mp = pl.getMCEntity(); var d = __SL_PD.get(mp).questData.activeQuests.get(java.lang.Integer.valueOf(id));
    if (!d || !d.quest.questInterface.isCompleted(mp)) return false;
    var C = java.lang.Class.forName('noppes.npcs.packets.server.SPacketQuestCompletionCheck', false, __SL_CL);
    var pkt = C.getDeclaredConstructor(java.lang.Integer.TYPE).newInstance(java.lang.Integer.valueOf(id));
    var f = C.getSuperclass().getDeclaredField('player'); f.setAccessible(true); f.set(pkt, mp);
    var h = C.getDeclaredMethod('handle'); h.setAccessible(true); h.invoke(pkt);
    if (pl.hasActiveQuest(id)) return false;
    try { pl.message('§6✦ Misión completada: §e' + d.quest.title); var t = '' + d.quest.completeText; if (t) pl.message(t); } catch (x) { }
    try { __SL_PD.get(mp).save(true); } catch (x) { }
    return true;
}
function interact(e) { try { if (e.type != 1 || !e.target || e.target.getType() != 2) return;
    var id = slBuscarEntrega(e.player, '' + e.target.getName()); if (id < 0) return;
    e.player.getTempdata().put('sl_entrega', id); e.player.getTimers().forceStart(7703, 60, false); } catch (x) { } }
function timer(e) { if (e.id != 7703) return; try { var t = e.player.getTempdata(); if (!t.has('sl_entrega')) return;
    var id = Number(t.get('sl_entrega')) | 0; t.remove('sl_entrega'); if (e.player.hasActiveQuest(id)) slEntregar(e.player, id); } catch (x) { } }
