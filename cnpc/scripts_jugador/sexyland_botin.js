// SexyLand: los objetos de Furnace Unsealed (Sukuna) y Anti-Magic solo se consiguen por misiones.
// Al abrir un contenedor (cofre, barril, etc.) se retiran de SUS ranuras (no del inventario del jugador)
// los objetos de esos mods y los pergaminos/libros con hechizos suyos, salvo los marcados con la etiqueta sl_mision.
var __SL_BOT_EMPTY = Java.type('net.minecraft.world.item.ItemStack').f_41583_;
var __SL_BOT_REG = Java.type('net.minecraftforge.registries.ForgeRegistries');
function slBotinVetado(st) {
    if (st == null || st.m_41619_()) return false;
    var tag = st.m_41783_();
    var ts = tag ? ('' + tag) : '';
    if (ts.indexOf('sl_mision') >= 0) return false;
    var id = '' + __SL_BOT_REG.ITEMS.getKey(st.m_41720_());
    if (id.indexOf('furnace_open:') == 0 || id.indexOf('antimagic:') == 0) return true;
    if (ts.indexOf('"furnace_open:') >= 0 || ts.indexOf('"antimagic:') >= 0) return true;
    return false;
}
function containerOpen(event) {
    try {
        var mp = event.player.getMCEntity();
        var inv = mp.m_150109_();
        var menu = event.container.getMCContainer();
        var slots = menu.f_38839_;
        var quitados = 0;
        for (var i = 0; i < slots.size(); i++) {
            var s = slots.get(i);
            if (s.f_40218_ === inv) continue;
            var st = s.m_7993_();
            if (slBotinVetado(st)) { s.m_5852_(__SL_BOT_EMPTY.m_41777_()); quitados++; }
        }
        if (quitados > 0) { menu.m_38946_(); java.lang.System.out.println('[SexyLand botin] retirados ' + quitados + ' objetos vetados al abrir contenedor: ' + event.player.getName()); }
    } catch (err) { java.lang.System.out.println('[SexyLand botin] error ' + err); }
}
