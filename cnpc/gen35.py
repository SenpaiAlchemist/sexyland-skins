# -*- coding: utf-8 -*-
# Aventureros del Gremio (VI): los pretendientes de Ushio la elfa (dialogos 10410-10419)
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/aventureros8"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
APPLY = []
BASE = 10410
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


# 0 ---------------- SEBASTIAN MICHAELIS ----------------
SB = P_("8", "Sebastian")
npc(0, "dfd5e2be-f0fa-41c7-bf6f-958af23b94f6", "sebastian_michaelis", "Sebastian Michaelis", "minecraft:block.chain.place",
    acc("Un hombre de modales impecables se inclina ante ti con la mano en el pecho. Lleva guantes blancos sin una sola mancha. Sus ojos, por un instante, brillan de un rojo intenso y luego vuelven a ser normales") + SB +
    "Bienvenido. Sebastian Michaelis, para servirle.\n\n"
    + acc("Sonríe con una cortesía que da un poco de miedo") + SB +
    "Actualmente, aventurero del Gremio. Antes, mayordomo. §7Y ante todo, un mayordomo endiabladamente bueno.",
    [("🎩 ¿Un mayordomo en el Gremio?", BLANCO, "Endiabladamente bueno",
      acc("Se ajusta los guantes, dedo a dedo") + SB +
      "Un mayordomo de una casa noble debe saber hacer de todo. Cocinar un banquete para veinte invitados en una hora. Restaurar un jardín arrasado antes del té. Bailar, tocar el violín, hablar seis idiomas...\n\n"
      "§7...y deshacerse de los intrusos sin manchar la alfombra.§r\n\n"
      + acc("Saca un cuchillo de plata de la manga y lo hace girar entre los dedos") + SB +
      "Uso la §ecubertería de plata§r como arma. Cuchillos, tenedores, a veces una bandeja. Los monstruos de las mazmorras no esperan que un hombre con frac les clave un tenedor de postre en el ojo.\n\n"
      "§7Edergart quiso ponerme a prueba con un ogro. Le serví el té mientras tanto. A Edergart, no al ogro."),
     ("😈 ¿Por qué te brillan los ojos?", ROJO, "El contrato",
      acc("La sonrisa no cambia, pero la habitación se enfría. Las sombras a su espalda parecen tener plumas negras") + SB +
      "Qué observador.\n\n"
      "Soy un §cdemonio§r. Hace tiempo, un niño de una casa noble me invocó en el peor momento de su vida. Hicimos un §8contrato§r: yo le serviría y le protegería hasta que cumpliera su venganza. A cambio, al final... §cme quedaría con su alma.§r\n\n"
      + acc("Se quita un guante. En el dorso de la mano tiene una marca, un sello negro") + SB +
      "Esta es la marca. El contrato terminó en otro mundo, de una forma que prefiero no contar. §7Desde entonces vago sin amo, y un demonio sin amo se aburre terriblemente.§r\n\n"
      "Por eso estoy aquí. El Gremio me da órdenes, y yo las cumplo. §7Con elegancia.§r\n\n"
      + SB + "Por cierto, la Alta Concordia aún no ha decidido si lo mío es \"magia\". Les preparé un pastel mientras deliberaban. §7Siguen deliberando."),
     ("🐈 ¿Te gustan los animales?", VERDE, "Los gatos",
      acc("Por primera vez, su expresión se suaviza de verdad") + SB +
      "Los §dgatos§r.\n\n"
      "Criaturas perfectas. Elegantes, independientes, crueles cuando quieren, suaves cuando les apetece. No obedecen a nadie. §7Me recuerdan a mí, pero con mejor pelaje.§r\n\n"
      + acc("Se agacha y acaricia a un gato callejero que ha aparecido de la nada. El gato ronronea") + SB +
      "En Valdoria hay un gato negro que duerme en el tejado de la taberna. Le dejo leche cada mañana. §7No se lo cuente a nadie. Un demonio con debilidad por los gatos pierde autoridad."),
     ("💘 ¿A quién le preparas el té?", ROSA, "Ushio",
      acc("Se queda inmóvil. Por primera vez desde que hablas con él, no tiene una respuesta preparada") + SB +
      "Hm.\n\n"
      + acc("Se aclara la garganta") + SB +
      "A §dUshio§r, la elfa del bosque.\n\n"
      "Los demonios no sentimos amor. Sentimos hambre. Durante siglos he mirado a los humanos como quien mira un plato: almas más o menos apetecibles.\n\n"
      "§7Pero a ella no la miro así.§r No me interesa su alma. Me interesa... cómo sostiene la taza con las dos manos. Cómo sopla el té aunque ya esté frío. Cómo se ríe cuando un gato le roba el pan.\n\n"
      + acc("Se lleva una mano al pecho, desconcertado") + SB +
      "§dEs la primera vez que algo me resulta irresistible y no quiero devorarlo.§r Es... profundamente molesto. Y delicioso."),
     ("💌 ¿Y qué piensas hacer?", ROSA, "La perfección",
      acc("Recupera la compostura y sonríe, demasiado tranquilo") + SB +
      "Lo que haría cualquier mayordomo: servirla mejor que nadie.\n\n"
      "Cada mañana aparece en su puerta una bandeja con té de rosas del bosque y bollos recién hechos. §7Ella cree que es un hada. No la he corregido.§r\n\n"
      "Los demás pretendientes son... §7entretenidos.§r El de los pastelitos de crema no sabe hacer masa quebrada. El del fuego azul cocina con pasión, pero sin técnica. El del castillo regala estrellas; yo le regalo un desayuno perfecto todos los días. §cLa constancia vence a la estrella fugaz.§r\n\n"
      + acc("Los ojos le brillan rojos un segundo") + SB +
      "§dSi algún día ella me pide que me quede a su lado... no haré contrato. No pediré nada a cambio.§r\n\n"
      "§7Eso, para un demonio, es la mayor locura posible. Y aun así lo haría.§r"),
     ("⚔ ¿Te preocupan los rivales?", MORADO, "Un análisis educado",
      acc("Saca un reloj de bolsillo y lo consulta mientras habla") + SB +
      "§bEl joven de la gravedad§r es orgulloso; el orgullo se desmorona con paciencia. §2El caballero espía§r me observa como yo le observo a él: nos entendemos. §6El mago del castillo§r tiene un demonio en la chimenea; Calcifer y yo hemos tenido conversaciones interesantes.\n\n"
      "§9El chico de las llamas azules§r es hijo de un demonio de verdad. Lo noto. Él también me nota a mí. §7Nos saludamos con educación y nos damos la espalda con cuidado.§r\n\n"
      "§cEl medio demonio de las orejas de perro§r me ladra cada vez que paso. Literalmente. §8El ser de los cuernos§r... es antiguo. Más que yo, quizá. Con él no bromeo.\n\n"
      + acc("Cierra el reloj con un clic") + SB +
      "No me preocupan. §7Un mayordomo de los Phantomhive no compite. Simplemente lo hace todo mejor.§r Pero la decisión es de ella. §dY eso es lo único que no puedo controlar.")],
    "Que tenga un buen día. Cierre la puerta al salir.",
    acc("Te tiende una lista escrita con letra perfecta") + SB +
    "Necesito §ehojas de té, rosas, azúcar, leche y harina fina§r. La despensa del Gremio no está a la altura de un desayuno digno de una dama elfa.\n\n"
    "Y si en las mazmorras encuentra §cvajilla de plata antigua§r, tráigamela. Me estoy quedando sin tenedores. §7Se quedan clavados en los monstruos.",
    ["§7*se ajusta los guantes blancos*", "Soy simplemente un mayordomo endiabladamente bueno.", "§dEl té de Ushio debe estar a 85 grados. Ni uno más.", "Sí, mi señor. ...Perdón, costumbre.", "§7*le brillan los ojos de rojo un instante*", "Un gato negro duerme en la taberna. Le debo leche."])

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
