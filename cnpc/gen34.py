# -*- coding: utf-8 -*-
# Aventureros del Gremio (VI): los pretendientes de Ushio la elfa (dialogos 10400-10409)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros7"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []
BASE = 10400
ROSA = 16733695

def npc(i, uuid, slug, nombre, sonido, intro, temas, despedida, encargo, lineas, titulo="Aventurero"):
    b = BASE + i * 10
    R, E = b, b + 7
    ops = [(t[0], b + 1 + k, t[1]) for k, t in enumerate(temas)]
    ops.append(("📜 ¿Tienes algún encargo para mí?", E, VERDE))
    ops.append((despedida, -1, GRIS))
    D[R] = dialog(R, nombre + " · Aventurero", intro, ops, sound=sonido)
    for k, t in enumerate(temas):
        did = b + 1 + k
        otros = [(o[0], b + 1 + j, o[1]) for j, o in enumerate(temas) if j != k]
        D[did] = dialog(did, nombre + ": " + t[2], t[3], otros + [("Volver", R, GRIS)])
    D[E] = dialog(E, nombre + ": Encargos", encargo, [("Volver", R, GRIS)])
    APPLY.append({"uuid": uuid, "slug": slug, "name": nombre, "title": titulo, "dialog": R, "lines": lineas})

def P_(color, n): return "§%s§l%s:§r " % (color, n)
def acc(t): return "§7§o(" + t + ")§r\n\n"


# 0 ---------------- INUYASHA ----------------
I = P_("c", "Inuyasha")
npc(0, "102ac901-2c10-4a5f-ae19-ed9d986b8e72", "inuyasha", "Inuyasha", "minecraft:entity.wolf.growl",
    acc("Un joven de pelo plateado larguísimo, con dos orejas de perro en lo alto de la cabeza y un traje rojo de tela gruesa, está sentado en la rama más alta de un árbol con los brazos cruzados. A su cintura cuelga una espada vieja y mellada en una vaina gastada") + I +
    "¡Keh! ¿Qué miras? ¿Nunca has visto unas orejas?\n\n"
    + acc("Las orejas se le mueven solas. Él finge que no") + I +
    "Inuyasha. Aventurero del Gremio, aunque no me hace falta ningún gremio para cortar monstruos. §7Edergart dice que si no firmo no me pagan. Así que firmé.",
    [("🐕 ¿Qué eres? ¿Hombre o demonio?", ROJO, "Medio demonio",
      acc("Salta del árbol y aterriza delante de ti sin hacer ruido") + I +
      "§cNinguna de las dos cosas.§r Soy un §6hanyō§r: medio demonio. Mi padre era el Gran General Perro, un demonio enorme que gobernaba las tierras del oeste. Mi madre era una princesa humana.\n\n"
      "Los humanos me echaban de sus aldeas por ser demonio. Los demonios me perseguían por ser humano. §7Crecí solo, comiendo lo que robaba y durmiendo en los árboles.§r\n\n"
      + acc("Se rasca una oreja, incómodo") + I +
      "Una noche al mes, la de luna nueva, §cpierdo mis poderes§r. Se me pone el pelo negro, se me van las orejas y soy un humano normal y corriente. §7Si se lo cuentas a alguien, te muerdo."),
     ("⚔ ¿Esa espada vieja sirve para algo?", ORO, "Colmillo de Acero",
      acc("Desenvaina. La espada oxidada se transforma en un instante en un colmillo gigantesco, casi tan alto como él, que zumba en el aire") + I +
      "§6Colmillo de Acero§r. La forjaron con un colmillo de mi padre. En la vaina parece un trasto; en mis manos, corta cien demonios de un golpe.\n\n"
      "Cuando el viento de un enemigo choca con el mío, aparecen unas grietas en el aire. Si las corto... §e¡Herida del Viento!§r Arrasa todo lo que hay delante.\n\n"
      + acc("La vuelve a envainar") + I +
      "§7La espada solo se transforma si la uso para proteger a alguien. Mi padre la hizo así. Un tipo pesado hasta después de muerto.§r\n\n"
      + I + "Ah, y §cno es magia§r, que ya me lo han preguntado los de la Alta Concordia. Es una espada. Que se haga grande es cosa suya."),
     ("🕳 ¿Cómo llegaste a Eldoria?", MORADO, "El pozo devorahuesos",
      acc("Mira hacia el suelo, serio por una vez") + I +
      "Por un pozo. En mi mundo había un pozo viejo donde tiraban los huesos de los demonios. Una chica de otro tiempo lo usaba para ir y venir entre su mundo y el mío.\n\n"
      "Un día salté dentro para seguirla... §7y no salí donde esperaba.§r Caí en un bosque de Eldoria, con un cielo distinto y monstruos que no conocía.\n\n"
      + acc("Se le baja una oreja") + I +
      "Antes de eso tuve... gente importante. Una sacerdotisa que me selló en un árbol cincuenta años. Otra chica que me despertó y me puso este rosario.\n\n"
      + acc("Tira del collar de cuentas que lleva al cuello. No se suelta") + I +
      "§cNo se quita.§r Si alguien dice la palabra mágica, me estampo contra el suelo. §7No pienso decirte cuál es. Ni lo intentes.§r\n\n"
      + I + "Ellas se quedaron en su mundo. Yo estoy aquí. §7Y ya está. No quiero hablar más de eso."),
     ("💘 ¿Por qué hueles el aire hacia el bosque?", ROSA, "Ushio",
      acc("Se pone rojo como su traje y se cruza de brazos de golpe") + I +
      "¡¿Q-qué dices?! ¡Estoy vigilando por si vienen demonios!\n\n"
      + acc("Las orejas apuntan directamente hacia el bosque. Él las aplasta con las manos") + I +
      "...Vale. §dUshio§r. La elfa.\n\n"
      "Huele a resina, a lluvia y a flores de noche. Lo noto desde la otra punta de Valdoria. §7Tengo buen olfato, es normal. No significa nada.§r\n\n"
      "La primera vez que la vi le gruñí. Creí que era una espía de los demonios. Ella no se asustó: me miró las orejas y me preguntó si podía tocarlas.\n\n"
      + acc("Se queda callado mucho rato") + I +
      "§dLe dije que no.§r Y luego le dije que bueno. Y luego me quedé quieto como un idiota mientras me rascaba detrás de las orejas.\n\n"
      "§c¡No se lo cuentes a nadie! ¡Y menos al del castillo andante, que se ríe de todo!"),
     ("💌 ¿Le vas a decir algo?", ROSA, "Keh",
      acc("Da una patada a una piedra") + I +
      "¿Decirle qué? ¿Que me gusta? ¡Keh! Yo no digo esas cosas. Los hanyō no vamos por ahí soltando cursiladas.\n\n"
      + acc("Baja la voz") + I +
      "§7Pero le dejo cosas.§r Un pescado que he cogido en el río. Una piel de zorro para el invierno. El otro día le dejé en la puerta una rama de cerezo con flores.\n\n"
      "Ella cree que es un animal del bosque. §dY me parece bien.§r\n\n"
      "Si algún monstruo se le acerca, le corto en dos con la Herida del Viento antes de que llegue a su casa. §7Eso sí que sé hacerlo.§r\n\n"
      + I + "Los otros le regalan estrellas, pasteles y poemas. §cYo la protejo.§r A ver quién gana."),
     ("⚔ ¿Qué piensas de los otros pretendientes?", BLANCO, "Rivales",
      acc("Se le eriza el pelo") + I +
      "¿Esos? ¡Keh!\n\n"
      "§eEl de los pastelitos§r tiene más fuerza que cabeza. Me cae bien. Le gané un pulso. §7Bueno, empatamos. Bueno, me ganó. ¡Fue trampa!§r\n"
      "§bEl de la gravedad§r me dejó pegado al suelo por llamarle \"cara de rayas\". §7Le debo una.§r\n"
      "§2El del traje§r me pregunta cosas de mi infancia con una libreta. Raro.\n"
      "§9El de la cola azul§r es medio demonio como yo. Cocina bien. §cDemasiado bien.§r\n"
      "§6El del castillo§r huele a perfume a tres calles. Ushio estornuda cuando pasa. §7Bien.§r\n"
      "§8El de los cuernos§r... ese no huele a nada. Ni a humano ni a demonio. §cNo me fío.§r\n\n"
      + acc("Se da la vuelta") + I +
      "Da igual. §dSi ella elige a otro, me aguanto.§r Pero que la cuide bien, o se las verá con Colmillo de Acero.")],
    "¡Keh! Lárgate ya.",
    acc("Te lanza un saco pequeño desde el árbol") + I +
    "Si vas a las mazmorras, tráeme §ecolmillos y garras de cualquier monstruo grande§r. Dicen que Colmillo de Acero puede absorber poder de otros demonios. §7Quiero probarlo.§r\n\n"
    "Y si ves a algún tipo rondando la casa de Ushio de noche... §cavísame a mí antes que a la guardia.§r\n\n"
    "§7Ah, y no me pidas que me siente. Lo digo en serio.",
    ["§7*mueve las orejas*", "¡Keh! No me importa nadie.", "§dHuele a lluvia... Ushio está cerca.", "Colmillo de Acero solo corta para proteger.", "¡No toques mis orejas! ...Bueno, solo ella.", "§7*olfatea el aire hacia el bosque*"])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump(APPLY, open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import json as _j
def q(s): return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'
cmds=[]
for a in APPLY:
    lines=",".join('{Song:"",Slot:%d,Line:%s}'%(i,q(l)) for i,l in enumerate(a['lines']))
    url="https://raw.githubusercontent.com/SenpaiAlchemist/sexyland-skins/sexy/skins/%s.png"%a['slug']
    cmds.append('data merge entity %s {NPCDialogOptions:[{DialogSlot:0,NPCDialog:{OptionType:1,Title:%s,Dialog:%d,DialogCommand:"",DialogColor:14737632}}],NpcLines:{Lines:[%s]},SkinUrl:%s}'%(a['uuid'],q(a['name']+' · Aventurero'),a['dialog'],lines,q(url)))
_j.dump(cmds,open(O+'/cmds.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok", len(D), min(D), max(D))
