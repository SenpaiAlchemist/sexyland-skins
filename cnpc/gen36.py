# -*- coding: utf-8 -*-
# Samael el Poeta: regalo de Navidad para Ushio (dialogos 10420-10449, funciones sexyland:poeta/*)
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/poeta')
from gen import *
from cnpcfmt import fmt
from poemas import POEMAS
O = OUT + "/poeta"; os.makedirs(O + "/dialogs", exist_ok=True); os.makedirs(O + "/functions", exist_ok=True)
D = {}; F = {}
ROSA = 16733695; NIEVE = 15790320
UUID = "27025a33-4b02-4fd1-9bfb-46ddac617a42"
R, REF, IDX, C1, C2, C3, DES = 10420, 10421, 10422, 10423, 10424, 10425, 10426
P0 = 10430
A = "§f§lSamael:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"

IDMAP = {}
def withcmd(s, name):
    did = json.loads(s.split('"DialogId": ')[1].split(",")[0]); IDMAP[did] = name; return s
def fn(name): return name

MUS = {"Mario Benedetti": ["pueblo.gymnopedie_satie", "pueblo.hogar_del_gremio", "pueblo.noche_estrellada"],
       "Pablo Neruda": ["castillo.canon_pachelbel", "pueblo.la_manana_grieg", "bardo.scarborough_fair"],
       "Federico García Lorca": ["bardo.greensleeves_laud", "mision.lamento", "valyria.claro_de_luna"],
       "Antonio Machado": ["bardo.balada_del_viajero", "castillo.minueto_bach", "castillo.greensleeves"],
       "Jaime Sabines": ["castillo.serenata_mozart", "mision.misterio", "castillo.primavera_vivaldi"],
       "Charles Baudelaire": ["valyria.claro_de_luna", "castillo.ambiente_salon", "mision.lamento"],
       "Rainer Maria Rilke": ["castillo.jesus_alegria_bach", "pueblo.noche_estrellada"]}
FX = {"Mario Benedetti": ("minecraft:snowflake", "minecraft:end_rod", "minecraft:block.amethyst_block.chime"),
      "Pablo Neruda": ("minecraft:nautilus", "minecraft:splash", "minecraft:ambient.underwater.enter"),
      "Federico García Lorca": ("minecraft:end_rod", "minecraft:white_ash", "minecraft:block.note_block.chime"),
      "Antonio Machado": ("minecraft:cherry_leaves", "minecraft:spore_blossom_air", "minecraft:block.note_block.flute"),
      "Jaime Sabines": ("minecraft:heart", "minecraft:flame", "minecraft:block.note_block.bell"),
      "Charles Baudelaire": ("minecraft:enchant", "minecraft:witch", "minecraft:block.enchantment_table.use"),
      "Rainer Maria Rilke": ("minecraft:glow", "minecraft:snowflake", "minecraft:block.beacon.activate")}

def fxfun(music, p1, p2, snd):
    return "\n".join([
        "stopsound @s record",
        "playsound sexyland:%s record @s ~ ~ ~ 0.8 1" % music,
        "playsound %s master @s ~ ~ ~ 0.6 1.2" % snd,
        "particle %s ~ ~1.2 ~ 1.4 1.1 1.4 0.02 70 normal @a" % p1,
        "particle %s ~ ~1.6 ~ 1.1 0.9 1.1 0.01 35 normal @a" % p2,
        "particle minecraft:snowflake ~ ~3 ~ 2.5 0.5 2.5 0.01 50 normal @a", ""])

# ---------- poemas ----------
cnt = {}
for i, (tit, aut, col, lines) in enumerate(POEMAS):
    did = P0 + i; n = i + 1
    k = cnt.get(aut, 0); cnt[aut] = k + 1
    music = MUS[aut][k]; p1, p2, snd = FX[aut]
    F["p%02d" % n] = fxfun(music, p1, p2, snd)
    body = "\n".join(("§%s§o%s§r" % (col, l)) if l else "" for l in lines)
    txt = ("§%s§l%d. %s§r\n§8§o— a la manera de %s —§r\n\n" % (col, n, tit, aut)) + body + "\n\n§8§o~ Samael, para Ushio ~"
    cuad = C1 if n <= 7 else (C2 if n <= 14 else C3)
    ops = []
    if n > 1: ops.append(("◀ Poema %d" % (n - 1), did - 1, GRIS))
    if n < 20: ops.append(("Poema %d ▶" % (n + 1), did + 1, ROSA))
    ops.append(("📖 Volver al cuaderno", cuad, AZUL))
    ops.append(("🕯 Volver con Samael", R, BLANCO))
    D[did] = withcmd(dialog(did, "Poema %d · %s" % (n, tit), txt, ops), fn("p%02d" % n))

def cuaderno(did, nombre, a, b, intro):
    ops = [("%d. %s" % (n, POEMAS[n - 1][0]), P0 + n - 1, ROSA if n % 2 else NIEVE) for n in range(a, b + 1)]
    ops.append(("◀ Volver al índice", IDX, GRIS))
    t = "§6§l%s§r\n\n" % nombre + intro + "\n\n" + "\n".join("§7%d.§r %s §8(%s)§r" % (n, POEMAS[n - 1][0], POEMAS[n - 1][1]) for n in range(a, b + 1))
    return dialog(did, nombre, t, ops)

D[C1] = cuaderno(C1, "Cuaderno I · Poemas 1–7", 1, 7, acc("Las primeras páginas tienen la letra apretada, como de alguien que escribía de noche y con frío") + "§7Lo cotidiano, el refugio, la marea. Lo primero que sentí.")
D[C2] = cuaderno(C2, "Cuaderno II · Poemas 8–14", 8, 14, acc("Aquí la tinta cambia de color. Hay una flor seca entre dos hojas") + "§7La luna, la herida, el camino. Lo que no supe callar.")
D[C3] = cuaderno(C3, "Cuaderno III · Poemas 15–20", 15, 20, acc("Las últimas páginas están escritas con cuidado, despacio, sin tachones") + "§7La alquimia, la devoción, la custodia. Lo que prometo.")

# ---------- indice ----------
D[IDX] = dialog(IDX, "Índice de los veinte poemas",
    acc("Samael saca de su abrigo tres cuadernos atados con un lazo rojo. Los sostiene un momento antes de dártelos, como si le costara soltarlos") + A +
    "Veinte poemas. No son míos del todo: los escribí escuchando a siete maestros que supieron decir lo que yo no sé decir solo.\n\n"
    "§eBenedetti§r me enseñó la ternura de lo pequeño. §bNeruda§r, el mar. §cLorca§r, la luna y la herida. §aMachado§r, el camino. §6Sabines§r, la urgencia. §5Baudelaire§r, la penumbra. §9Rilke§r, el silencio que acompaña.\n\n"
    + acc("Baja la voz") + A + "§7Pero cada palabra la puse yo. Y cada una tiene tu nombre, aunque no lo diga.",
    [("📕 Cuaderno I · Poemas 1–7", C1, ROSA), ("📗 Cuaderno II · Poemas 8–14", C2, ROSA), ("📘 Cuaderno III · Poemas 15–20", C3, ROSA), ("◀ Volver con Samael", R, GRIS)])

# ---------- reflexion ----------
D[REF] = withcmd(dialog(REF, "Samael: Lo que significas",
    acc("Samael se sienta en el banco de piedra. Mira la nieve mucho rato antes de hablar, con las manos juntas, como quien reza sin creer del todo") + A +
    "Voy a decirte algo, Ushio, y te pido que no me interrumpas, porque si me interrumpes no tendré valor para terminar.\n\n"
    "Yo creía que el invierno era una estación. Luego entendí que era un sitio donde uno vive cuando deja de esperar cosas. Viví mucho tiempo allí. Me acostumbré al frío como uno se acostumbra a una habitación sin ventanas: dejas de echar de menos la luz porque ya no recuerdas cómo era.\n\n"
    "§7Y entonces apareciste tú.§r\n\n"
    "No hiciste nada extraordinario. Esa es la parte que más me asusta. No me salvaste de ningún dragón. Solo te reíste de algo, un día cualquiera, y yo me di cuenta de que llevaba años sin oír un sonido así. Y de que lo necesitaba. Como se necesita el agua. Como se necesita respirar.\n\n"
    + acc("Se le quiebra un poco la voz. Se recompone") + A +
    "Soy orgulloso. Lo sabes. Me cuesta admitir que alguien me importa, porque admitirlo es quedarse desarmado, sin escudo, a merced de la otra persona. §cY eso da miedo.§r Da un miedo terrible querer a alguien de verdad, porque de repente tu felicidad ya no depende solo de ti.\n\n"
    "Pero esta noche no quiero ser orgulloso. Esta noche quiero ser sincero.\n\n"
    "§dMe importas, Ushio.§r Me importas cuando estás bien y cuando no lo estás. Me importa si has comido, si has dormido, si alguien te ha hecho daño. Me importan tus silencios tanto como tus palabras. Me importa la persona que eres cuando nadie te mira.\n\n"
    "§dTe quiero.§r No como se quiere en los cuentos, con trompetas y castillos. Te quiero como se quiere a una lámpara en mitad de la noche: sin necesitar que sea el sol, agradeciendo simplemente que esté encendida.\n\n"
    + acc("Te mira por fin") + A +
    "Para esta Navidad no te deseo riquezas ni gloria. Te deseo paz. Te deseo días en los que no tengas que ser fuerte. Te deseo gente que te cuide como mereces. Te deseo que sepas, aunque sea un poco, lo valiosa que eres.\n\n"
    "§7Y si alguna vez lo olvidas... vuelve aquí. Estos cuadernos te lo recordarán.§r",
    [("📖 Abrir los veinte poemas", IDX, ROSA), ("◀ Volver", R, GRIS)]), fn("reflexion"))
F["reflexion"] = fxfun("valyria.claro_de_luna", "minecraft:snowflake", "minecraft:end_rod", "minecraft:block.amethyst_block.resonate")

# ---------- despedida ----------
D[DES] = withcmd(dialog(DES, "Samael: Feliz Navidad",
    acc("Samael se levanta y se sacude la nieve del abrigo. Sonríe por primera vez sin esconder nada") + A +
    "Ya está. Ya lo he dicho. Siento que me he quitado un peso de encima y, a la vez, que te he dado lo más pesado que tengo: lo que siento.\n\n"
    "No espero nada a cambio, Ushio. De verdad. Un regalo que pide algo a cambio no es un regalo, es un trato. Esto es solo para ti.\n\n"
    + acc("Las campanas de Valdoria suenan a lo lejos. Empieza a nevar más fuerte") + A +
    "§d¡Feliz Navidad!§r Que esta noche el frío se quede fuera, que alguien te abrace fuerte, y que cuando mires la nieve te acuerdes de que, en algún lugar de Eldoria, hay un poeta que la mira pensando en ti.\n\n"
    "§7Los cuadernos son tuyos. Llévatelos cuando quieras.",
    [("🎁 Recibir el cuaderno de poemas", R + 7, ROSA), ("📖 Releer un poema", IDX, AZUL), ("❄ Hasta pronto, Samael", -1, GRIS)]), fn("despedida"))
F["despedida"] = "\n".join(["stopsound @s record", "playsound sexyland:pueblo.noche_estrellada record @s ~ ~ ~ 0.8 1",
    "playsound minecraft:block.bell.use master @s ~ ~ ~ 0.5 0.8",
    "particle minecraft:firework ~ ~2.5 ~ 1.5 1 1.5 0.05 120 normal @a",
    "particle minecraft:heart ~ ~2 ~ 1 0.6 1 0 12 normal @a",
    "particle minecraft:snowflake ~ ~4 ~ 3 0.5 3 0.01 120 normal @a", ""])

# ---------- libro (solo Ushio84; tambien SenpaiAlchemist para revisarlo) ----------
def pages():
    out = [json.dumps({"text": "", "extra": [
        {"text": "\n\n  Veinte poemas\n   para Ushio\n\n", "color": "dark_red", "bold": True},
        {"text": "  Navidad en Eldoria\n\n", "color": "dark_gray", "italic": True},
        {"text": "   de Samael, el Poeta", "color": "black", "italic": True}]}, ensure_ascii=False)]
    for i, (tit, aut, col, lines) in enumerate(POEMAS):
        chunks, cur, size = [], [], 0
        for l in lines:
            w = 1 + len(l) // 19
            if size + w > 10 and cur: chunks.append(cur); cur, size = [], 0
            cur.append(l); size += w
        if cur: chunks.append(cur)
        for j, c in enumerate(chunks):
            ex = []
            if j == 0: ex += [{"text": "%d. %s\n" % (i + 1, tit), "color": "dark_red", "bold": True}, {"text": "(%s)\n\n" % aut, "color": "dark_gray", "italic": True}]
            ex.append({"text": "\n".join(c), "color": "black"})
            out.append(json.dumps({"text": "", "extra": ex}, ensure_ascii=False))
    out.append(json.dumps({"text": "", "extra": [{"text": "\n\nFeliz Navidad, Ushio.\n\n", "color": "dark_red", "bold": True},
        {"text": "Que nunca te falte una lámpara encendida.\n\n", "color": "black", "italic": True}, {"text": "— Samael", "color": "dark_gray"}]}, ensure_ascii=False))
    return out
def snbt_str(s): return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"
PG = pages()
book = 'written_book{title:"Veinte poemas para Ushio",author:"Samael",generation:0,resolved:1b,sl_mision:1b,display:{Lore:[\'{"text":"Un regalo de Navidad","color":"gray","italic":true}\']},pages:[%s]}' % ",".join(snbt_str(p) for p in PG)
F["libro"] = "\n".join([
    "execute if entity @s[name=Ushio84,tag=!sl_poeta_libro] run give @s " + book + " 1",
    "execute if entity @s[name=Ushio84,tag=!sl_poeta_libro] run tellraw @s [\"\",{\"text\":\"🎁 Samael te entrega sus tres cuadernos, atados con un lazo rojo.\",\"color\":\"light_purple\",\"italic\":true}]",
    "execute if entity @s[name=Ushio84,tag=!sl_poeta_libro] run particle minecraft:heart ~ ~2 ~ 0.8 0.5 0.8 0 20 normal @a",
    "execute if entity @s[name=Ushio84,tag=!sl_poeta_libro] run playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.6 1.4",
    "execute if entity @s[name=Ushio84,tag=sl_poeta_libro] run tellraw @s {\"text\":\"Ya tienes los cuadernos de Samael. Él siempre tendrá otra copia guardada en el corazón.\",\"color\":\"gray\",\"italic\":true}",
    "tag @s[name=Ushio84] add sl_poeta_libro",
    "execute if entity @s[name=SenpaiAlchemist] run give @s " + book + " 1",
    "execute if entity @s[name=!Ushio84,name=!SenpaiAlchemist] run tellraw @s {\"text\":\"Samael aprieta los cuadernos contra el pecho: «Lo siento. Estos son solo para ella».\",\"color\":\"gray\",\"italic\":true}", ""])
D[R + 7] = withcmd(dialog(R + 7, "Samael: El cuaderno", acc("Samael desata el lazo rojo y te entrega los tres cuadernos con las dos manos") + A + "Para que me leas cuando yo no esté cerca.", [("◀ Volver", R, GRIS), ("❄ Hasta pronto", -1, GRIS)]), fn("libro"))

# ---------- raiz ----------
D[R] = withcmd(dialog(R, "Samael · El Poeta",
    acc("Nieva sobre el bosque. Un joven de pelo blanco y abrigo oscuro te espera junto a un pequeño fuego, con tres cuadernos atados con un lazo rojo sobre las rodillas. Al verte se pone en pie demasiado deprisa, como quien llevaba horas ensayando este momento y aun así no está preparado") + A +
    "Ushio...\n\n"
    + acc("Respira hondo") + A +
    "Feliz Nochebuena.\n\n"
    "Sé que esperabas a cualquiera menos a mí, aquí, con este frío. No traigo oro ni espadas. No sé hacer regalos que se compren. Lo único que tengo son palabras, y las he estado guardando todo el invierno como quien guarda brasas en el bolsillo para que no se le congelen las manos.\n\n"
    "§dEsta noche son tuyas.§r\n\n"
    "§7No tienes que decir nada. Solo... quédate un rato.",
    [("🕯 Escuchar lo que Samael tiene que decirte", REF, ROSA), ("📖 Abrir los veinte poemas de amor", IDX, ROSA), ("❄ Despedirse de Samael", DES, GRIS)], sound="minecraft:block.amethyst_block.chime"), fn("inicio"))
F["inicio"] = fxfun("pueblo.gymnopedie_satie", "minecraft:snowflake", "minecraft:end_rod", "minecraft:block.amethyst_block.chime")

LINES = ["§7*mira la nieve caer sin parpadear*", "§dLas palabras también abrigan.", "Hay amores que se acercan y amores que velan siempre.",
         "§7*aprieta tres cuadernos contra el pecho*", "Amar a alguien de verdad asusta... y aun así me quedo.", "§dEsta noche el frío se queda fuera.",
         "Te escribo desde la noche, que es donde se escriben las cosas verdaderas.", "§7*sopla sobre sus manos heladas*", "No traigo oro. Traigo lo que siento.",
         "§dFeliz Navidad, Ushio.", "Que nunca te falte una lámpara encendida.", "§7*se le escapa una sonrisa al oír pasos en la nieve*"]

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
for k, v in F.items(): open(f"{O}/functions/{k}.mcfunction", "w", encoding="utf-8").write(v)
CM = {str(d): [c for c in F[n].split("\n") if c.strip()] for d, n in IDMAP.items()}
js_src = """// SexyLand: Samael el Poeta (regalo de Navidad para Ushio). Musica y efectos al abrir cada dialogo.
var SL_POETA = %s;
function dialog(e) {
    try {
        var lst = SL_POETA['' + e.dialog.getId()]; if (!lst) return;
        var nm = e.player.getName();
        for (var i = 0; i < lst.length; i++) e.npc.executeCommand('execute as ' + nm + ' at @s run ' + lst[i]);
    } catch (x) { java.lang.System.out.println('[SexyLand poeta] ' + x); }
}
""" % json.dumps(CM, ensure_ascii=False)
open(O + "/sexyland_poeta.js", "w", encoding="utf-8").write(js_src)
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
cmd = 'data merge entity %s {NPCDialogOptions:[{DialogSlot:0,NPCDialog:{OptionType:1,Title:"Samael · El Poeta",Dialog:%d,DialogCommand:"",DialogColor:16733695}}],NpcLines:{Lines:[%s]},SkinUrl:"https://raw.githubusercontent.com/SenpaiAlchemist/sexyland-skins/sexy/skins/alex_poeta.png",Scripts:[{Console:[],ScriptList:[{Line:"sexyland_poeta.js"}],Script:""}],ScriptEnabled:1b}' % (UUID, R, ",".join('{Song:"",Slot:%d,Line:%s}' % (i, q(l)) for i, l in enumerate(LINES)))
json.dump([cmd], open(O + "/cmds.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", len(D), sorted(D)[:3], sorted(D)[-1], len(F), "book pages", len(PG), "book chars", len(book))
