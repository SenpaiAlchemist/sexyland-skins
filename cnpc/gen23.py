# -*- coding: utf-8 -*-
# El Loco: marginado lucido de Valdoria (dialogos 10140-10147). No toca su modelo 3D.
from gen import *
from cnpcfmt import fmt
import os, json
O = OUT + "/loco"; os.makedirs(O + "/dialogs", exist_ok=True)
D = {}
LO = "§8§lEl Loco:§r "
def acc(t): return "§7§o(" + t + ")§r\n\n"
R, GREMIO, CASAS, CORONA, ALTARES, TIEMBLA, OJO, LUCIDO, CIELO = range(10140, 10149)

D[R] = dialog(R, "El Loco",
    acc("Está sentado en el suelo, rascando un trozo de tiza contra la piedra. Dibuja un círculo, lo tacha y vuelve a empezar. Los cascabeles del gorro tintinean cuando ladea la cabeza") + LO +
    "Tú has contado los pasos hasta aquí, ¿verdad? Treinta y uno. Todo el mundo cuenta treinta y uno. Nadie se pregunta quién puso la piedra número treinta y dos.\n\n"
    "§7Siéntate o no te sientes. La tiza no espera a nadie.",
    [("📜 Háblame del Gremio", GREMIO, VERDE),
     ("👑 ¿Quién manda de verdad en Valdoria?", CASAS, ORO),
     ("🌑 ¿Qué es eso que tiembla bajo la ciudad?", TIEMBLA, MORADO),
     ("🪶 ¿Qué haces aquí, en el margen?", 10149, BLANCO)],
    sound="minecraft:block.note_block.chime")

D[GREMIO] = dialog(GREMIO, "El Loco: Monedas y cicatrices",
    acc("Se ríe sin ruido. Solo le tiemblan los hombros") + LO +
    "Ahí dentro hay un hombre que cuenta papeles y otro que cuenta cuerpos. Edergart apunta quién sale. Cynan apunta quién vuelve. §fNadie apunta la resta§r.\n\n"
    "Te dan una licencia para que, si te pudres en una cuneta, la cuneta tenga nombre. Eso es lo que llaman honor: §7que alguien firme tu ausencia con buena letra§r.\n\n"
    "Yo miro a los que vuelven. Sangre, barro, eso es lo normal. Pero últimamente algunos traen §5polvo de ruina en las botas§r y un olor que no es de bandido. Un encargo empieza oliendo a camino... §7y acaba oliendo a algo mucho más viejo.§r\n\n"
    "§7Corre detrás de las monedas, aventurero. Las cicatrices ya corren detrás de ti.",
    [("👑 ¿Y quién paga esas monedas?", CASAS, ORO),
     ("🌑 ¿Qué hay fuera de los muros?", TIEMBLA, MORADO),
     ("Volver", R, GRIS)])

D[CASAS] = dialog(CASAS, "El Loco: Tres casas",
    acc("Dibuja tres cuadrados con la tiza. Luego une los tres con una sola línea que pasa por debajo de todos") + LO +
    "Tres casas. Una reza, otra mide, otra firma. Y las tres duermen sobre el mismo sótano.\n\n"
    "La gente cree que se pelean. §fSe pelean§r, sí... como tres perros que discuten a quién le toca el hueso, sin mirar quién lo dejó en el plato.\n\n"
    "§7¿De cuál quieres que me ría primero?",
    [("♛ De la Corona", CORONA, ORO),
     ("✝ De la Catedral y la Torre", ALTARES, AZUL),
     ("Volver", R, GRIS)])

D[CORONA] = dialog(CORONA, "El Loco: El trono",
    acc("Se quita el gorro, lo sostiene como una corona y hace una reverencia ridícula al aire") + LO +
    "Veo a un rey de pie en mitad de su casa, §fsujetando el techo con las dos manos§r. Sonríe para que nadie note que la madera cruje por dentro.\n\n"
    "El Emperador no tiene miedo de las espadas. Tiene miedo de que alguien §fpregunte en voz alta§r. Por eso tiene a uno que escucha detrás de las puertas y a otro que cuelga estandartes cuando algo huele mal.\n\n"
    "Plácido sabe tu nombre antes que tu madre. Migi sabe qué color ponerte encima para que nadie vea la mancha.\n\n"
    "Y las ballestas nuevas sin marca... §7ah, las ballestas no tienen padre. Como yo. Pero alguien les engrasó los dientes. Y hay §6llaves viejas§r rodando por los caminos que nadie debería tener ganas de abrir.",
    [("✝ ¿Y la Catedral y la Torre?", ALTARES, AZUL),
     ("🌑 ¿Qué esconden todos?", TIEMBLA, MORADO),
     ("Volver", CASAS, GRIS)])

D[ALTARES] = dialog(ALTARES, "El Loco: Agua y éter",
    acc("Escupe en la tiza, la mira brillar y la frota contra la manga") + LO +
    "En la Catedral te dan agua que sisea y te dicen que temas a la serpiente que ofrece respuestas. §fYo ofrezco respuestas§r. Gratis. Y nadie me quema, porque nadie me cree.\n\n"
    "En la Torre lo apuntan todo. Luego lo vuelven a apuntar distinto. Hay un cuarto que cerraron hace treinta y un años y §7la cerradura está por fuera§r. Pregúntate por qué alguien encierra una habitación... desde fuera.\n\n"
    "Rezar encima de una cerradura no impide que §fla llave gire por debajo§r. Y tachar una línea de tinta no doma lo que §5ya rompió el cielo una vez§r.\n\n"
    "Uno reza para no ver. El otro mide para no sentir. §7Ninguno de los dos duerme bien.",
    [("♛ ¿Y la Corona?", CORONA, ORO),
     ("🌑 ¿Qué es lo que temen?", TIEMBLA, MORADO),
     ("Volver", CASAS, GRIS)])

D[TIEMBLA] = dialog(TIEMBLA, "El Loco: Lo que tiembla",
    acc("Pega la oreja al suelo. Cierra los ojos. Se queda así tanto rato que empiezas a pensar que se ha dormido") + LO +
    "§5Ahí está§r. ¿No lo oyes? Como una cuerda de laúd tensa debajo de la plaza. Alguien clavó una espada muy grande en algo muy viejo. No es acero, no es piedra: es algo que §faguanta la respiración§r. Mantiene cerrada una puerta que §5ya huele a humo§r.\n\n"
    "Lo que hay detrás no está muerto. §7Solo está mal sujeto.§r\n\n"
    "Los guardias dicen que son carros. Los sacerdotes, que son pecados. Los de la Torre, que son lecturas normales.\n\n"
    "§7Yo digo que las cosas que duermen también se dan la vuelta en la cama.",
    [("👁 ¿Y esos dibujos de un ojo?", OJO, MORADO),
     ("☄ ¿Qué es lo que cayó?", CIELO, ROJO),
     ("📜 ¿Saben algo en el Gremio?", GREMIO, VERDE),
     ("Volver", R, GRIS)])

D[OJO] = dialog(OJO, "El Loco: Dos ojos",
    acc("Dibuja un ojo en la piedra. Abierto. Sin párpado. Luego, despacio, dibuja otro al lado... y le pasa la tiza por encima, de lado a lado, hasta borrarle la pupila") + LO +
    "Hay un ojo que lo ve todo y no puede cerrarse. §fPobre bicho§r. Imagínate no poder parpadear nunca.\n\n"
    "Y hay otros que se arrancaron la vista a propósito, para no tener que mirar lo que hacen. Esos se esconden mejor. §5Esos llevan la marca donde nadie mira: en la muñeca, cuando estrechan la mano§r.\n\n"
    "§7Uno vigila. Los otros no quieren ser vistos. Y tú, aventurero, ¿hacia cuál de los dos estás mirando ahora mismo?",
    [("🕯 ...¿Quién eres tú en realidad?", LUCIDO, BLANCO),
     ("Volver", TIEMBLA, GRIS)])

D[LUCIDO] = dialog(LUCIDO, "El Loco: Sin cascabeles",
    acc("Por un instante, deja de sonreír. Los cascabeles se quedan quietos. Te mira a los ojos con una calma que da más miedo que cualquier risa") + LO +
    "Antes tenía nombre. Y un sitio en una mesa larga, en una torre, donde se apuntaban cosas que no se deben apuntar. O quizá estaba en la plaza la noche que el cielo se partió. §7Ya no sé cuál de los dos recuerdos es mío.§r\n\n"
    "Sé que miré donde no debía. Y que lo que miré §fme devolvió la mirada§r.\n\n"
    "Ahora soy El Loco. §fEs el único oficio en Valdoria en el que nadie te manda callar§r... porque ya nadie te escucha.\n\n" +
    acc("Recoge la tiza y vuelve a sonreír, como si no hubiera pasado nada") +
    "§7Vete ya. Y cuenta los pasos al salir. Si te salen treinta y dos... no vuelvas por aquí.",
    [("Me voy.", -1, GRIS),
     ("Volver al principio", R, GRIS)],
    sound="minecraft:block.bell.resonate")

D[CIELO] = dialog(CIELO, "El Loco: El cielo roto",
    acc("Mira hacia arriba un largo rato, como si buscara una grieta entre las nubes") + LO +
    "Hubo un tiempo en que allí arriba se sentaban en círculo. §6El Cónclave§r. Todos de acuerdo, todos brillando. Hasta que uno dijo que no.\n\n"
    "Y el círculo se partió. Y lo que se partió §fcayó§r. Unos dicen que cayó en el mar, otros que en el norte. Yo sé dónde cayó: §5justo debajo de una plaza muy bonita, por la que pasáis todos los días sin mirar al suelo.§r\n\n"
    "§7Por eso hay una espada clavada. No para matarlo. Para que no se levante.",
    [("🌑 ¿Y cuánto aguantará?", TIEMBLA, MORADO),
     ("🕯 ¿Cómo sabes tú todo eso?", LUCIDO, BLANCO),
     ("Volver", R, GRIS)])

for k, v in D.items(): open(f"{O}/dialogs/{k}.json", "w", encoding="utf-8").write(fmt(v))
json.dump({"uuid": "5574a981-ba74-4c70-a063-47f87e3881f9", "dialog": R,
           "lines": ["§7*rasca la tiza contra la piedra*", "Treinta y uno... treinta y uno... ¿y el treinta y dos?", "§8Las cosas que duermen también se dan la vuelta.", "Edergart cuenta papeles. Cynan cuenta cuerpos. Yo cuento los que faltan.", "§7*los cascabeles tintinean sin viento*"]},
          open(O + "/apply.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok", sorted(D))
