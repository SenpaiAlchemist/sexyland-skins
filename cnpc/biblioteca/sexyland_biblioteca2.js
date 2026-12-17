// SexyLand - Biblioteca del Gremio v2: libros literarios (fantasia oscura) en las 30 estanterias talladas
// (x 681-690, y 89-91, z 213). Coloca una estanteria cada 10 eventos tick del NPC (~5 s) para no cargar el servidor.
var SL_X0 = 681, SL_X1 = 690, SL_Y0 = 89, SL_Y1 = 91, SL_Z = 213;
// SexyLand - Biblioteca del Gremio: libros literarios (fantasia oscura, cronica de camino)
// Cada libro: t = titulo (<=32, contiene "Aventurero"), s = subtitulo, a = autor/narrador, c = [[capitulo, texto], ...]
var LIBROS = [

// ======================= CRONICAS GENERALES =======================
{ t: "Un Aventurero sin Nombre", s: "Crónica de camino", a: "Un escriba del Gremio", c: [
 ["La tinta", "Llegó con las botas abiertas por la puntera y una espada que había sido de otro. Edergart no levantó la vista. Mojó la pluma, esperó a que la gota cayera sobre el secante y preguntó el nombre.\n\nEl muchacho dijo uno. Edergart escribió otro: «Aspirante». Aquí los nombres se ganan después."],
 ["El cruce", "El contrato era sencillo: seis bajas en el cruce del molino, cuatro huesos como prueba. Llovía desde el mediodía. A la tercera hora el barro le llegaba a las espinillas y la espada pesaba como un ancla.\n\nEl primer zombi salió de la cuneta. El segundo, de detrás del primero. Nadie le había dicho que los muertos no se cansan."],
 ["Lo que pesa un hueso", "Volvió de noche, cojeando, con cuatro huesos envueltos en un trapo y una brecha en la ceja que le cerraba el ojo. Edergart contó los huesos dos veces. Luego dejó una moneda sobre el mostrador sin decir nada.\n\nEsa noche el muchacho no durmió. Escuchaba la lluvia y pensaba que mañana volvería a salir."],
 ["Epílogo", "Hoy su nombre está escrito en el registro con tinta buena. No lo copiaré aquí. Quien quiera saberlo, que baje al cruce del molino cuando llueve y pregunte a los que aún esperan en la cuneta.\n\nEllos lo recuerdan."]]},

{ t: "El Aventurero del Barro", s: "Relato de fogata", a: "Contado por Cynan, apuntado por quien escuchaba", c: [
 ["La caravana", "Éramos seis y un carro de sal. El contrato pagaba bien, demasiado bien, y eso tendría que habernos avisado. Al tercer día, en el paso del norte, el carro se hundió hasta los ejes. Mientras empujábamos, oímos el primer chasquido.\n\nBallestas. Nuevas. Sin una sola marca de herrero."],
 ["La retirada", "No eran bandidos. Los bandidos gritan. Estos no dijeron una palabra. Cayó el de la lanza, cayó el chico que llevaba el mapa. Yo grité que soltáramos el carro, y nadie discutió.\n\nUn contrato torcido no se cumple: se sobrevive. El que no aprende eso, no vuelve para aprender lo siguiente."],
 ["La cuenta", "Volvimos cuatro. Edergart apuntó «contrato fallido» y debajo, en letra más pequeña, «carga perdida». No escribió los nombres de los dos que quedaron en el paso.\n\nYo sí. Los llevo aquí, debajo de la lengua. Por eso hablo poco, chico. Pásame el pan."]]},

{ t: "El Loco y el Aventurero", s: "Testimonio recogido junto a la muralla", a: "Anónimo", c: [
 ["El borde", "Lo encontré donde termina el empedrado y empieza el barro, hablando con una piedra. Le pregunté si estaba bien. Me miró como se mira a un niño que pregunta si el agua moja.\n\n—Tú llevas insignia —dijo—. Entonces bajas. Todos los de la insignia bajan, tarde o temprano."],
 ["Bajo la plaza", "—La espada de la plaza no es un adorno —me susurró, agarrándome la manga—. Es un cerrojo. Y los cerrojos no se ponen para guardar lo que vale. Se ponen para guardar lo que muerde.\n\nLuego se rió, y la risa le duró tanto que tuve que irme."],
 ["La advertencia", "Antes de que me fuera me puso en la mano algo caliente. Era una piedrecita con un ojo dibujado, sin párpado.\n\n—Cuando la tierra tiemble —dijo—, mira quién no se sorprende.\n\nLa tiré al río. Esa noche la encontré otra vez en mi bota."]]},

{ t: "El Último Aventurero de la Ruta", s: "Memoria de un superviviente", a: "Un Veterano de Ruta, sin firma", c: [
 ["Las insignias", "Cuando eres Recluta, todo contrato parece el más peligroso de tu vida. Cuando eres Veterano de Ruta, sabes cuál lo será, y lo aceptas igual, porque alguien tiene que hacerlo y los Reclutas aún no saben leer el cielo."],
 ["El puesto helado", "Nos mandaron al puesto del norte. Los mensajes hablaban de flechas que congelaban la sangre. Éramos tres. Al segundo día quedábamos dos. Al cuarto encontramos el puesto: la guarnición seguía en sus puestos, de pie, blancos como la sal.\n\nLos esqueletos llegaron con la ventisca."],
 ["La última hoguera", "Encendí fuego con la mesa del capitán y quemé los mapas cuando se acabó la madera. Mi compañero no despertó al amanecer. Yo bajé solo, con su insignia en el bolsillo.\n\nEdergart la colgó en el tablón de los caídos. Yo pedí el siguiente contrato. Es lo único que sé hacer."]]},

{ t: "Tinta y Plomo de un Aventurero", s: "Cuaderno del mostrador", a: "Atribuido a Edergart, Secretario", c: [
 ["El registro", "Todo lo que entra por esa puerta pasa por mi pluma. Las cuotas, los contratos, las bajas. No juzgo a nadie: anoto. Un nombre bien escrito vale más que una canción, porque las canciones se olvidan y el registro no."],
 ["El sello", "El plomo pesa. Por eso lo uso. Un contrato sellado con plomo no se lleva el viento ni se pierde en el bolsillo de un borracho. Cuando estampo el sello, el aventurero oye el golpe y entiende que ya no puede fingir que no firmó."],
 ["El nombre tachado", "Una vez, la copia del registro volvió de palacio con un nombre tachado. No pregunté quién lo tachó. Al día siguiente, aquel aventurero no vino a cobrar.\n\nNo he vuelto a ver esa letra. Tampoco he dejado de buscarla en cada copia que vuelve."]]},

{ t: "Cantar del Aventurero Ahogado", s: "Cantar áspero de puerto", a: "Se canta en la taberna del muelle", c: [
 ["Primera copla", "Bajó al arrecife con la marea quieta,\ncon un cuchillo corto y la deuda completa.\nLos ahogados lo vieron, no dijeron nada:\nel agua no avisa, el agua te traga."],
 ["Segunda copla", "Quince cayeron, uno por uno,\ny el decimosexto no era ninguno:\nera el reflejo de su propia cara\nmirándolo desde el agua parada."],
 ["Última copla", "Volvió con la concha y la sal en los ojos,\ncobró su moneda, pagó sus despojos.\nY si alguna noche lo oyes cantar,\nno es él quien canta: es el fondo del mar."]]},

{ t: "El Aventurero de la Brecha", s: "Relato de una prueba de rango", a: "Un Azote de la Brecha", c: [
 ["Guts", "Guts no me deseó suerte. Me miró las manos, luego las botas, y dijo que volviera si podía. No había crueldad en su voz, sólo cansancio, como quien ya ha enterrado a demasiados que tenían mis mismas ganas."],
 ["El fuego", "Ignis no es una bestia. Es un caballero hecho de lo que queda cuando el fuego deja de ser fuego. Me derritió el escudo en el primer golpe. En el segundo, aprendí a no estar donde caía el tercero.\n\nLa Monstruosidad vino después. De esa no recuerdo casi nada. Sólo el ruido."],
 ["La vuelta", "Le llevé a Guts netherita y varas de blaze, y una mano que ya no cierra del todo. Asintió una vez. Eso fue todo.\n\nY luego me dio un papel doblado con un acertijo. Dijo que, si algún día quería ser Campeón, tendría que encontrar una sala que no existe."]]},

// ======================= AVENTUREROS JUGADORES =======================
{ t: "El Primer Aventurero", s: "Crónica de fundación", a: "Un escriba del Gremio", c: [
 ["El primer nombre", "En la primera página del registro hay un solo nombre, escrito dos veces: una como Afiliado y otra como Aventurero. Arven Goldwyn firmó antes que nadie, y desde entonces todo el Gremio camina sobre esa firma."],
 ["El Gran Maestre", "No se le ve a menudo en el salón. Cuando aparece, la conversación baja un tono sin que nadie lo pida. Es el único que puede recomendar a un Afiliado para Aventurero, y el único que tiene la llave de las Arcas.\n\nDicen que sabe lo que hay bajo los cimientos. Nadie se lo ha preguntado dos veces."],
 ["La sombra", "Su edicto cerró las puertas del Gremio a quien no lleva acreditación. Algunos lo llamaron soberbia. Los que habían perdido compañeros por culpa de un intruso lo llamaron justicia.\n\nArven no dio explicaciones. Un Gran Maestre no discute: decide, y carga con lo decidido."]]},

{ t: "Valha y el Juramento Aventurero", s: "Memoria del mostrador", a: "Un escriba del Gremio", c: [
 ["El mismo día", "Valha Holheart entró, superó la prueba, pagó la cuota y ascendió como quien cruza una calle que ya conoce. No preguntó por los rangos. Preguntó por los contratos que nadie quería."],
 ["Las pruebas completas", "En el registro de Edergart hay una marca que casi nunca se usa: un pequeño círculo junto al nombre, para los contratos entregados sin que falte nada. Junto al nombre de Valha hay tantos círculos que la columna parece un collar."],
 ["Lo que no se apunta", "Nadie sabe de dónde vino. Ella tampoco lo cuenta. En el Gremio eso se respeta: aquí se pregunta por lo que haces, no por lo que dejaste atrás.\n\nPero los veteranos dicen que camina como quien ya ha visto caer una ciudad."]]},

{ t: "SirCalus, Aventurero de la Mano", s: "Crónica de una caída y un ascenso", a: "Un veterano del Gremio", c: [
 ["La Mano", "Hubo un tiempo en que la Mano del Emperador era un nombre que se decía en voz baja. SirCalus se plantó delante de quien lo llevaba y no bajó la espada. Cuando terminó, Eldoria tenía una nueva Mano Derecha del Emperador."],
 ["El mostrador", "Aun así, firmó en el Gremio como cualquiera. Pagó su cuota, perdió su primera afiliación y la volvió a ganar. Edergart no le hizo ninguna concesión. SirCalus no la pidió."],
 ["El umbral", "Cruzó el Umbral entre Mundos guiado por el alquimista Hohenheim y su nombre quedó escrito en el registro de umbrales de la Torre. Volvió con dos artes que pocos conocen y con los ojos de alguien que ha visto el mundo doblarse."],
 ["El cielo", "Últimamente se detiene en la puerta antes de entrar y mira hacia arriba, como si esperara que alguien le respondiera.\n\nLos más supersticiosos dicen que alguien lo hace."]]},

{ t: "El Aventurero que Nadie Vio", s: "Rumor de salón", a: "Anónimo", c: [
 ["La ficha", "Lord Alaric von Draken. Noble de casa antigua. Firmó la afiliación y el ascenso el mismo día, pagó sin regatear y no dio más explicaciones de las necesarias. Su ficha está en regla. Eso es todo lo que dice el registro."],
 ["La puerta", "Adrián Esguero jura que nunca le ha abierto la puerta de la Zona de Aventureros. Y sin embargo, Lord Alaric aparece dentro, junto a la chimenea, como si llevara horas allí.\n\nCuando alguien le pregunta cómo ha entrado, sonríe y cambia de tema."],
 ["Lo que se dice", "Hay quien jura haberlo visto en la plaza a la misma hora en que lo veían en el Gremio. Hay quien dice que, cuando él está cerca, las velas arden más rectas.\n\nEdergart sólo dice que su ficha está en regla, y que lo demás no es asunto del registro."]]},

// ======================= AVENTUREROS NPC =======================
{ t: "El Aventurero de la Hoja Inversa", s: "Relato de taberna", a: "Contado por una vecina de Valdoria", c: [
 ["El barrendero", "Barría el suelo del Gremio con una escoba vieja y una sonrisa de disculpa. Pelo rojo, una cicatriz en cruz en la mejilla. Decía «este humilde vagabundo» como quien pide perdón por existir. Nadie le hacía caso."],
 ["La noche del cruce", "Hasta la noche en que los asaltantes entraron en la calle del pozo. Lo vi salir con la escoba todavía en la mano y una espada al revés en la otra. El filo miraba hacia él.\n\nCayeron siete. Ninguno murió. Ninguno volvió a levantarse esa noche."],
 ["El juramento", "Al día siguiente seguía barriendo. Le pregunté por qué no los mató. Se tocó la cicatriz y por un instante sus ojos fueron de otro color.\n\n—Porque ya lo hice demasiadas veces —dijo—. Y uno sigue barriendo, aunque haya manchas que no se van."]]},

{ t: "El Aventurero de Cinco Monedas", s: "Crónica burlona", a: "Un aprendiz de la Catedral", c: [
 ["Los carteles", "Aparecieron una mañana en todas las paredes: «¡DIOS DELIVERY! Lo que necesites, por cinco monedas». El Sumo Sacerdote los mandó arrancar. A la mañana siguiente había el doble."],
 ["El encargo", "Una viuda escribió su nombre en una pared del mercado y dejó una moneda de cobre. Quería que alguien encontrara a su hijo, perdido en el pantano. Esa misma noche, un joven de chándal y bufanda se presentó en su puerta.\n\nVolvió al amanecer con el chico a la espalda y barro hasta las cejas."],
 ["La calamidad", "No cobró las cinco monedas. Sólo la de cobre. Al irse, la viuda vio algo en sus ojos que no era de un recadero: algo viejo, cansado, que había matado por encargo mucho antes de aprender a salvar.\n\nYato dice que es un dios. Esa viuda le ha levantado un altar de piedras."]]},

{ t: "El Aventurero que Leía", s: "Cuaderno de campaña", a: "Un Recluta que sirvió a sus órdenes", c: [
 ["El libro naranja", "Kakashi Hatake no levantó la vista del libro en todo el camino. Pelo plateado, máscara, un ojo tapado. Le pregunté si no le preocupaba la emboscada. Pasó página.\n\n—Llegan por la izquierda —dijo—. Dentro de dos minutos."],
 ["El ojo", "Llegaron por la izquierda. Él cerró el libro, se levantó la banda del ojo y durante un instante el aire olió a tormenta. Cuando terminó, los asaltantes estaban en el suelo y él volvía a leer, en la misma página."],
 ["La lección", "Esa noche le pregunté cómo se hace uno así. Tardó en contestar.\n\n—Llegando tarde a demasiados sitios —dijo—. Los que rompen las reglas son escoria. Los que abandonan a sus compañeros, peor que escoria.\n\nNo volvió a hablar hasta Valdoria."]]},

{ t: "El Aventurero de Agua y Hambre", s: "Relato de fogata", a: "Un explorador del Gremio", c: [
 ["El amable", "Rimuru Tempest saluda a todo el mundo. Sonríe, pregunta por tu familia, recuerda tu nombre. Juraría que una vez le vi el brazo rebotar como gelatina, pero era tarde y había bebido."],
 ["La cueva", "En la cueva de los colmillos el techo cedió y quedamos encerrados con algo grande. Rimuru dio un paso adelante y dijo que no miráramos.\n\nMiré. La sombra de Rimuru se abrió como una boca. La bestia no gritó. Simplemente dejó de estar."],
 ["El hambre", "Al salir le pregunté qué era. Se rascó la cabeza, avergonzado.\n\n—Algo que tiene mucha hambre —dijo— y que ha decidido ser amable.\n\nDesde entonces le devuelvo el saludo. Con mucho cuidado."]]},

{ t: "Aventurero de Espada de Madera", s: "Crónica de taberna", a: "El tabernero del muelle", c: [
 ["El holgazán", "Gintoki Sakata debe tres meses de leche de fresa en esta taberna. Duerme en los bancos, se rasca la cabeza y jura que mañana paga. Lleva una espada de madera en el cinto. Los niños se ríen de ella."],
 ["La noche del muelle", "La noche que los contrabandistas quisieron cobrarse el muelle, él estaba durmiendo en el banco de siempre. Se levantó despacio, bostezando, y les pidió que no hicieran ruido.\n\nLa espada de madera rompió tres espadas de acero. Los niños dejaron de reírse."],
 ["El alma", "Le pregunté por qué no lleva una de verdad.\n\n—Porque esta no la cargo con nada que no quiera cargar —dijo, y se terminó mi leche.\n\nSigue debiendo tres meses. Que los deba. Hay deudas que es mejor no cobrar."]]},

{ t: "La Máscara del Aventurero", s: "Testimonio anónimo", a: "Alguien que prefiere no firmar", c: [
 ["La esquina", "En el Gremio hay una esquina donde la luz no llega del todo. Allí espera un hombre con una máscara en espiral y un solo agujero para el ojo. Nunca lo ves llegar. Sólo descubres que estaba allí cuando habla."],
 ["El contrato", "Aceptó el contrato que nadie quería: recuperar a un aprendiz atrapado en una grieta. Entró por un sitio donde no había entrada. Salió con el aprendiz por otro sitio donde tampoco la había.\n\nEl aprendiz no quiere hablar de lo que vio dentro."],
 ["Lo que pesa", "Una vez, sin la gente cerca, lo oí hablar solo. Decía un nombre de mujer. Decía «perdón».\n\nNo sé qué hizo Obito antes de llegar a Eldoria. Sólo sé que lleva la máscara como quien lleva una lápida."]]},

{ t: "El Aventurero que se Perdía", s: "Relato cómico y no tanto", a: "Un compañero de ruta", c: [
 ["Las tres espadas", "Roronoa Zoro levanta pesas dormido. Lo juro. Pelo verde, tres espadas, una cicatriz sobre el ojo. Fuimos juntos a la Ruta del Este. Él iba delante. Ese fue el primer error."],
 ["El camino", "Tardamos dos días en llegar a un sitio que estaba a medio día. Zoro insistía en que el camino se había movido. A la tercera vuelta ya no sé si tenía razón.\n\nCuando por fin encontramos a los saqueadores, él ya estaba en medio de ellos. No sé cómo llegó antes que yo."],
 ["La promesa", "Esa noche me contó que la espada blanca era de una amiga muerta, y que le prometió ser el mejor espadachín del mundo.\n\n—¿Y si te pierdes antes? —le dije.\n\n—Entonces llegaré por otro camino.\n\nEs lo más sensato que le he oído."]]},

{ t: "El Aventurero de Mil Almas", s: "Confesión junto a la ventana", a: "Recogida por un escriba del Gremio", c: [
 ["La ventana", "Van Hohenheim se sienta junto a la ventana y mira a su hijo desde lejos. Nunca se acerca. Edward finge no verlo. Los dos lo hacen tan bien que el resto del salón aprende a no mirar."],
 ["Xerxes", "—Nací esclavo —me dijo una noche—, en un reino que ya no existe. Un ser en un frasco me dio un nombre. Su rey me quitó todo lo demás.\n\nMedio millón de almas viven dentro de él. Dice que las conoce a todas por su nombre. Dice que les habla cuando no puede dormir."],
 ["El precio", "Abrió un portal para un paladín del Gremio sin pedir nada para sí. Le pregunté por qué.\n\n—Porque la alquimia exige un intercambio equivalente —dijo—. Y yo aún debo demasiado.\n\nLuego volvió a mirar a Edward, que seguía fingiendo no verlo."]]},

{ t: "Aventurero de Brazo de Hierro", s: "Crónica de un contrato sumergido", a: "Un buzo del Gremio", c: [
 ["El círculo", "Edward Elric dibuja círculos con tiza en el suelo del Gremio. Abrigo rojo, trenza rubia, un brazo que suena a metal. Si dices algo sobre su estatura, prepárate para correr."],
 ["El monumento", "Bajamos al monumento sumergido por el contrato del Círculo. Los guardianes nos cortaron el paso con rayos que hervían el agua. Ed juntó las manos, tocó la piedra, y el muro se abrió como si nunca hubiera estado cerrado."],
 ["El hermano", "Al salir me enseñó un manuscrito mojado. Busca una forma de devolverle el cuerpo a su hermano, cuyo alma vive atada a una armadura.\n\n—Para obtener algo, hay que dar algo del mismo valor —dijo.\n\nNo le pregunté qué había dado él. Le faltaban un brazo y una pierna para contestar."]]},

{ t: "El Aventurero más Joven", s: "Cuaderno de un Recluta", a: "Bell Cranel, según sus propias notas", c: [
 ["El miedo", "Hoy he aceptado mi primer contrato de verdad. Arañas y esqueletos en la cueva del norte. Edergart dice que no es trabajo para uno solo. Tiene razón. He ido solo igual."],
 ["La cueva", "Tenía tanto miedo que me temblaban las rodillas. Pero cuando la primera araña saltó, mi cuerpo se movió antes que yo. Corrí más que nunca. Hacia delante, no hacia atrás. No sé de dónde salió eso."],
 ["La meta", "He vuelto con hilo y huesos, y una herida que Gigi me ha curado riñéndome. Me he quedado mirando el tablón de los rangos un buen rato.\n\nAlgún día llegaré arriba. No por la gloria. Porque hay alguien a quien quiero alcanzar."]]},

{ t: "El Aventurero sin Magia", s: "Relato a gritos", a: "Un vecino del pantano", c: [
 ["El ruido", "Se le oía llegar antes de verlo. Asta grita. Grita cuando saluda, grita cuando come, grita cuando entrena. Bajito, musculoso, con una espada negra que parece demasiado grande para él."],
 ["Las brujas", "Las brujas del pantano maldecían a los aldeanos y los convertían en otra cosa. Nadie con magia quería acercarse: sus hechizos se volvían contra ellos.\n\nAsta no tiene magia. Ni una gota. Por eso las maldiciones le resbalaban. Por eso su espada las cortaba."],
 ["La terquedad", "Cuando volvió, cubierto de barro y de cortes, le pregunté si no le daba vergüenza no tener magia en un mundo de magos.\n\n—¡NO ME VOY A RENDIR! —gritó.\n\nNo era respuesta. Pero, viéndolo, entendí que no necesitaba otra."]]},

{ t: "El Aventurero que Ardía", s: "Crónica de fogata", a: "Un herrero de Valdoria", c: [
 ["La antorcha", "Natsu Dragneel se comió la llama de mi antorcha. No es una forma de hablar. Se la comió, sonrió con la boca echando humo y me preguntó si tenía más."],
 ["Fuego ajeno", "Cuando los blazes bajaron del Nether por la grieta del este, quemaron dos granjas antes de que llegara el Gremio. Natsu entró en el incendio como quien entra en casa.\n\nDijo que ese fuego no era suyo, que olía raro. Se lo comió igual."],
 ["El dragón", "Esa noche, junto a la forja, me habló del dragón que lo crió y que un día desapareció sin despedirse. Lo busca en cada llama.\n\nNo sé si lo encontrará. Pero cada vez que enciendo la forja, juraría que el fuego se aparta un poco, por respeto."]]},

{ t: "Aventurero entre Malditos", s: "Relato del cementerio", a: "El sepulturero de Valdoria", c: [
 ["El chico", "Yuji Itadori ayuda a cavar tumbas sin que nadie se lo pida. Pelo rosado, sudadera remendada, siempre de buen humor. Dice que su abuelo le pidió que ayudara a la gente. Que muriera rodeado de gente."],
 ["Los que no descansan", "Cuando los muertos empezaron a levantarse en el cementerio viejo, fue el primero en saltar la verja. Pelea con los puños. Pega como si el puño llegara dos veces.\n\nAl terminar, enterró a cada uno otra vez. Con cuidado."],
 ["Lo que lleva dentro", "Una noche le vi una boca abrirse en la mejilla. Me dijo que no me preocupara, que era un inquilino molesto.\n\n—Mientras yo esté al mando —dijo—, no hará daño a nadie.\n\nLo dijo sonriendo. Me pareció el hombre más solo de Valdoria."]]},

{ t: "El Aventurero del Escudo", s: "Crónica de un desconfiado", a: "Un mercader del cruce", c: [
 ["La bolsa", "Naofumi Iwatani no suelta la bolsa de monedas ni para comer. Capa verde, escudo en el brazo, mirada de quien ya ha sido traicionado una vez y no piensa repetir."],
 ["El cruce del río", "La bestia del cruce mató a dos carreteros antes de que él llegara. No llevaba espada. Sólo el escudo. Se plantó delante de mi carro y aguantó.\n\nAguantó tanto que la bestia se cansó antes que él."],
 ["La confianza", "Al terminar me cobró hasta la última moneda, y luego me devolvió dos para que reparara la rueda.\n\n—No te equivoques —dijo—. No lo hago por ti.\n\nLo hacía por mí. Hay hombres que protegen mejor de lo que hablan."]]},

{ t: "Mil Años de un Aventurero", s: "Notas sobre una elfa", a: "Un aprendiz de la Torre", c: [
 ["El grimorio", "Frieren tarda un rato en levantar la vista del grimorio. Pelo blanco en dos coletas, mirada tranquila. Lleva más de mil años viva y aún colecciona hechizos inútiles: uno para que florezcan las flores, otro para quitar el óxido de las estatuas."],
 ["Magia prestada", "Los invocadores del bosque robaban magia que no entendían. Frieren los encontró en un claro. No levantó la voz. Lanzó un hechizo tan simple que ninguno se molestó en protegerse.\n\nEra el más antiguo de todos. Por eso funcionó."],
 ["El tiempo", "Le pregunté si no se cansa de ver morir a todos.\n\n—Antes no prestaba atención —dijo—. Un compañero tardó diez años en caminar a mi lado. Lo entendí cuando ya no estaba.\n\nAhora presta atención. Por eso viaja con el Gremio."]]},

{ t: "El Aventurero sin Bendición", s: "Crónica de un mercenario", a: "Un contable del Gremio", c: [
 ["Las monedas", "Toji Fushiguro cuenta monedas sin mirarte. Corpulento, una cicatriz en la boca. No tiene ni una chispa de magia, ni de fe, ni de nada. Los sacerdotes dicen que es como un hueco en el mundo."],
 ["Contrato sin nombre", "Aceptó el contrato que no tenía nombre: limpiar un bastión del Nether lleno de brutos. Pidió el doble. Edergart pagó.\n\nVolvió solo, sin un rasguño, con el oro de los brutos atado al cinto. No contó cómo. Tampoco nadie se atrevió a preguntar."],
 ["El hueco", "Una vez, borracho, me dijo que tuvo un hijo. Que lo vendió por dinero, o lo dejó, o lo perdió. No terminó la frase.\n\nAl día siguiente me miró como si no me conociera. Contó sus monedas. Todas estaban."]]},

{ t: "El Aventurero Negro", s: "Relato de quien lo vio luchar", a: "Un superviviente de la Brecha", c: [
 ["La espada", "Guts no se gira cuando le hablas. Brazo de hierro, armadura negra, una espada que parece un trozo de muralla. Lleva una marca en el cuello que sangra cuando cae la noche."],
 ["La noche", "Acampamos junto a la Brecha. A medianoche la marca empezó a sangrar y las cosas vinieron. No eran monstruos de este mundo. Eran peores.\n\nGuts no durmió. Luchó hasta el amanecer, de espaldas a nuestra hoguera, sin decir una palabra."],
 ["El precio de seguir", "Por la mañana le pregunté cómo aguanta.\n\n—Si dejo de luchar —dijo—, me alcanzan.\n\nNo sé si hablaba de los monstruos o de otra cosa. Ahora examina a los que quieren ser Azote de la Brecha. Ninguno vuelve igual."]]},

{ t: "El Aventurero de la Taberna", s: "Cuento de jarra", a: "Un cliente habitual", c: [
 ["La cerveza", "Meliodas te sirve una jarra que no has pedido y sonríe como si os conocierais de siempre. Es rubio, bajito, con una espada rota al cinto. Su cerveza es malísima. Nadie se lo dice."],
 ["El capitán", "Cuando el Wither salió de la fortaleza y avanzó hacia el puesto de vanguardia, Meliodas dejó la jarra en la barra. Por una vez no sonreía.\n\nDicen que cuando volvió, la espada rota seguía rota. El Wither, también."],
 ["La pena", "Le pregunté cuántos años tiene. Se rió y me sirvió otra.\n\n—Demasiados para esta cerveza —dijo.\n\nDetrás de la sonrisa hay algo que no envejece y que no puede morir. Él lo llama castigo. Yo lo he visto cargar con él cada noche, sirviendo jarras."]]},

{ t: "El Aventurero Vendado", s: "Crónica de un fanfarrón invencible", a: "Un Capitán de Vanguardia", c: [
 ["La venda", "Satoru Gojō te saluda con dos dedos y una sonrisa enorme. Altísimo, pelo blanco, una venda negra sobre los ojos. Dice que la lleva porque ve demasiado. Lo dice en broma. No es broma."],
 ["El último escalón", "Examina a los que quieren ser Campeones. Me mandó contra tres señores del abismo y me dijo que, si moría, me recordaría «un ratito».\n\nCuando volví, se bajó la venda. Sus ojos eran del color del cielo cuando no hay nubes."],
 ["El más fuerte", "Le pregunté si nunca ha perdido.\n\n—Perder no —dijo—. Llegar tarde, sí.\n\nY por un momento la sonrisa se le fue. Luego volvió, más grande, como un muro que alguien vuelve a levantar."]]},

{ t: "El Aventurero de los Muertos", s: "Testimonio de una viuda", a: "Una vecina del camino del norte", c: [
 ["El rincón", "Ichigo mira fijamente los rincones vacíos. Pelo naranja, ceño fruncido, una espada enorme y negra. La gente cree que está loco. Yo también lo creía."],
 ["La señora", "Le pregunté qué miraba. Me dijo que a una señora que murió en el camino del norte y no sabía que estaba muerta. Me describió su chal. Era el de mi madre.\n\nNo lloré delante de él. Se lo agradecí luego."],
 ["El paso", "Esa noche fue al camino del norte. Volvió de madrugada y me dijo que ya estaba, que mi madre se había ido tranquila.\n\nNo sé qué hizo. Sólo sé que desde entonces, cuando paso por ese camino, no siento frío."]]},

{ t: "Aventurero de una Explosión", s: "Crónica de un desastre glorioso", a: "Un compañero de ruta, todavía sordo", c: [
 ["El bastón", "Megumin abre la capa de golpe, alza el bastón y se presenta como la mayor maga de la explosión de su clan. Sombrero puntiagudo, parche en el ojo. Sólo sabe un hechizo. Lo dice con orgullo."],
 ["El fuerte", "Teníamos que sacar a unos saqueadores de un fuerte en ruinas. Le pedí algo discreto. Me sonrió.\n\nDonde estaba el fuerte ahora hay un lago. Los saqueadores ya no son un problema. El fuerte, tampoco."],
 ["El precio", "Después del hechizo no se puede mover. La llevé a la espalda hasta Valdoria mientras me explicaba, emocionada, la belleza del estruendo.\n\nCobramos el contrato. Me pitaron los oídos una semana. Volvería a ir con ella."]]},

{ t: "El Aventurero Hueco", s: "Notas de un carcelero", a: "Un antiguo guardia de la prisión de la Isla", c: [
 ["La mirada", "Gabimaru no tiene expresión. Se sienta con las piernas cruzadas y te mira como si fueras un mueble. Dicen que fue el asesino más temido de su aldea. Dicen que no siente nada."],
 ["La isla", "Lo trajeron condenado. Lo intentamos ejecutar de mil maneras y ninguna funcionó. No porque fuera inmortal: porque no quería morir.\n\nTenía una mujer esperándolo. Eso era todo. Eso era suficiente."],
 ["El Gremio", "Ahora acepta contratos con la misma cara vacía. Pero cobra, guarda la moneda y la cuenta dos veces.\n\nUna vez le vi sonreír mientras miraba una flor. No se lo contéis. Me mataría sin cambiar de cara."]]},

{ t: "El Aventurero de las Sombras", s: "Informe que nadie pidió", a: "Firmado por una tal «Alfa»", c: [
 ["El normal", "Cid Kagenou es tan normal que no lo recordarías al día siguiente. Saluda con timidez exagerada, tropieza a propósito, pide contratos de recados. Nadie sospecha de él. Eso es exactamente lo que quiere."],
 ["La noche", "Cuando la luna está alta, en algún lugar de Valdoria, un hombre de abrigo negro aparece sobre un tejado y dice cosas muy dramáticas sobre las sombras. Los criminales que lo ven no vuelven a delinquir. La mayoría no vuelve a nada."],
 ["La verdad", "Él cree que se lo inventa todo. Cree que las conspiraciones que derrota son un juego que se ha montado en la cabeza.\n\nNo lo son. Por desgracia para Eldoria, y por suerte para nosotros, nunca se lo hemos dicho."]]},

{ t: "Aventurero de las Mil Espadas", s: "Relato de un arquero", a: "Un guardia de la muralla", c: [
 ["La capa roja", "Archer te observa con media sonrisa y los brazos cruzados. Piel morena, pelo blanco, capa roja. Dicen que fue un héroe en otro mundo. Él dice que fue un error."],
 ["La colina", "Cuando el ejército de saqueadores llegó a la colina del este, éramos doce. Él se puso delante. Del aire salieron espadas, una tras otra, como si un herrero invisible las forjara en el momento.\n\nAguantó la colina hasta que llegaron refuerzos."],
 ["El ideal", "Le pregunté por qué lucha si cree que su sueño era un error.\n\n—Porque el sueño era bonito —dijo—, aunque el que lo soñó no lo fuera.\n\nLuego se fue a cocinar. Cocina mejor que Gigi. No se lo digáis."]]},

{ t: "El Aventurero que Subió Solo", s: "Crónica de un cazador", a: "Un Rastreador de Ruinas", c: [
 ["La sombra", "Jin-Woo se apoya en la pared con un abrigo negro. Su sombra en el suelo no se mueve igual que él. Llegó al Gremio como el más débil de todos. Nadie le quería en sus grupos."],
 ["La mazmorra", "Bajó solo a una mazmorra de la que nadie había vuelto. Tardó siete días. Cuando salió, detrás de él caminaban soldados de sombra con las caras de los monstruos que había matado."],
 ["El ascenso", "Ahora sube de rango tan deprisa que Edergart tiene que afilar la pluma dos veces por semana.\n\n—No soy fuerte —me dijo—. Sólo no paro.\n\nSu sombra, detrás, asintió."]]},

{ t: "El Aventurero que No Moría", s: "Cuento de taberna", a: "Contado por el propio Ban, que miente mucho", c: [
 ["El zorro", "Ban está tumbado sobre una mesa con una jarra en la mano. Alto, pelo blanco, sonrisa de zorro. Robó la fuente de la juventud hace siglos. Desde entonces no puede morir."],
 ["La pelea", "En la taberna del muelle, siete matones le apuñalaron a la vez. Se levantó, se sacudió el polvo y les pidió que pagaran su ronda.\n\nLa pagaron. Después le invitaron a la siguiente. Nadie se atrevió a irse antes que él."],
 ["Lo único", "Le pregunté si no echa de menos poder morir.\n\nSe le borró la sonrisa por primera vez.\n\n—Echo de menos a alguien que sí pudo —dijo.\n\nLuego pidió otra jarra y volvió a sonreír, como si nada."]]},

{ t: "El Aventurero Medio Demonio", s: "Crónica de un cazador de demonios", a: "Un sacerdote que preferiría no admitirlo", c: [
 ["La tarta", "Dante tiene los pies encima de la mesa y come tarta de fresas con total tranquilidad. Abrigo rojo, pelo blanco, dos pistolas en el cinto. Debe dinero a medio Valdoria."],
 ["La grieta", "Cuando el portal del sótano de la Torre escupió demonios, la Catedral mandó a sus mejores. Volvieron la mitad.\n\nDante entró silbando. Salió silbando. Llevaba una tarta nueva bajo el brazo que nadie sabe de dónde sacó."],
 ["La sangre", "Es hijo de un demonio. Caza demonios. No ve la contradicción.\n\n—Mi padre los encerró —dijo—. Yo los mantengo encerrados. Es negocio familiar.\n\nEl Sumo Sacerdote dice que es una abominación. También le pagó el contrato."]]},

{ t: "Aventurero de la Tinta Mágica", s: "Cuaderno de una aprendiz", a: "Una aprendiz sin licencia", c: [
 ["La mariposa", "Qifrey dibuja un símbolo con pluma y tinta en el aire y se convierte en una mariposa de luz. Sombrero de ala ancha, un parche discreto sobre el ojo. Es el maestro más amable que he tenido."],
 ["La lección", "Me enseñó que la magia no es un don: es dibujo. Que cualquiera puede aprenderla si sabe trazar. Me dijo que no se lo contara a la Torre, que a algunos no les gusta que la magia sea de todos."],
 ["El parche", "Una vez se le cayó el parche. Debajo no había ojo, sino una cicatriz con forma de símbolo.\n\nSe lo volvió a poner deprisa, sonriendo.\n\nDesde ese día sé que el maestro amable busca algo. Y que no descansará hasta encontrar a quien le quitó el ojo."]]},

{ t: "El Aventurero de Dos Espadas", s: "Crónica de mazmorra", a: "Un Caminante de Frontera", c: [
 ["El negro", "Kirito se aparta de la pared y te mide con la mirada. Vestido de negro, dos espadas cruzadas a la espalda. Te pregunta si sabes esquivar o sólo sabes golpear. Hay que contestar bien."],
 ["La mazmorra", "Bajamos al nivel más hondo de la mazmorra de cristal. El jefe tenía tres fases. A la tercera, Kirito desenvainó la segunda espada.\n\nNo sé contarlo. Fue como ver llover hacia arriba."],
 ["El jugador", "Esa noche me dijo que una vez estuvo atrapado en un mundo del que sólo se salía ganando. Que perdió a gente que no pudo salvar.\n\n—Por eso llevo dos —dijo—. Por si la primera no llega."]]},

{ t: "El Aventurero de Armadura Negra", s: "Relato de un cazador de colosos", a: "Un Veterano de Ruta", c: [
 ["El yelmo", "Momon lleva una armadura negra abollada en mil sitios. Nunca se quita el yelmo. Su voz es grave, tranquila, como si nada en el mundo pudiera sorprenderle."],
 ["El coloso", "El coloso de la sierra aplastó tres aldeas. Momon fue solo. Dos espadas, una en cada mano. Desde el valle sólo se oía el metal contra la piedra, durante horas.\n\nAl amanecer, la sierra tenía un pico menos."],
 ["Lo que no se ve", "Una vez, de noche, junto al fuego, le vi levantar un poco el yelmo para beber. No había cara debajo. Sólo una luz roja, como dos brasas.\n\nNo dije nada. Él tampoco. Al día siguiente me pagó el doble."]]},

{ t: "El Aventurero que Medía el Mundo", s: "Notas de un ayudante de laboratorio", a: "Un Recluta que cargaba los frascos", c: [
 ["La pizarra", "Senku Ishigami no reza ni conjura: mide. Pelo verde de puntas imposibles, una pizarra llena de fórmulas, frascos que burbujean en una sala que no figura en ningún plano del Gremio. Fuego verde en las paredes. Telarañas sobre los libros."],
 ["Valoria", "Me llevó al otro lado del portal. Un mundo roto, dijo, donde fuego, agua, tierra y vacío dejaron de obedecer sus reglas. Yo veía monstruos. Él veía datos.\n\n—Todo tiene una causa —repetía, mientras anotaba cómo se pudría la carne de un gólem—. Y si tiene causa, se puede entender."],
 ["Diez mil millones", "Cuando por fin descubrió algo, se rió a carcajadas en mitad de Valoria, con el Devorador todavía humeando a nuestros pies.\n\n—Diez mil millones por ciento —dijo—. Alguien abrió esta grieta desde nuestro lado.\n\nNo me dijo quién. Creo que todavía lo está midiendo."]]},

{ t: "El Aventurero Silencioso", s: "Mapa comentado", a: "Un cartógrafo del Gremio", c: [
 ["El mapa", "Link no habla. Sonríe y señala con la cabeza el mapa enrollado al cinto. Túnica verde, mirada limpia. Cuando habla, dice tres palabras y todas son útiles."],
 ["Las ruinas", "Su mapa está lleno de cruces, flechas y llaves dibujadas. Templos en la jungla, mazmorras bajo los lagos, islas en el cielo a las que nadie más ha subido.\n\nUna vez le pregunté cómo llegó a una de ellas. Señaló hacia arriba."],
 ["El regreso", "Siempre vuelve. Herido, sin flechas, con la túnica rota, pero vuelve. Deja el mapa nuevo sobre mi mesa y se va sin esperar las gracias.\n\nEn una esquina del último había escrito una sola palabra: «Valor»."]]},

{ t: "El Aventurero de los Colmillos", s: "Crónica de una cazadora", a: "Un aprendiz de exorcista", c: [
 ["Los frascos", "Fiona afila una daga curva mientras te habla. Lleva frascos de colores colgados al cinto y un rosario de colmillos al cuello. Si la contratas, cobra por cabeza. Si quieres aprender, por pregunta."],
 ["El Campeón", "Los Campeones son bestias que han sobrevivido demasiado. Más grandes, más listas, con algo en los ojos que se parece al odio. Fiona cazó uno en el bosque de los ahorcados.\n\nVolvió con un colmillo más en el rosario y la daga mellada."],
 ["Los muertos", "Por la noche le pregunté si no le dan miedo los muertos que caza.\n\n—Los muertos no —dijo—. Los vivos que los despiertan.\n\nLuego me dio un frasco azul y me dijo que lo bebiera si alguna vez oía mi nombre en un cementerio."]]}
];

// ---------------- utilidades ----------------
function slLimpio(s) { return ("" + s).replace(/§[0-9a-fk-or]/g, ""); }
function slPaginas(texto, max) {
  max = max || 200; var out = [], cur = "", parr = ("" + texto).split("\n");
  for (var i = 0; i < parr.length; i++) {
    var lin = parr[i];
    if (i > 0) { if (slLimpio(cur + "\n").length > max && cur.length) { out.push(cur); cur = ""; } else if (cur.length) cur += "\n"; }
    var trozos = lin.split(" ");
    for (var j = 0; j < trozos.length; j++) {
      var w = trozos[j]; if (!w.length) continue;
      var sep = (cur.length && cur.charAt(cur.length - 1) != "\n") ? " " : "";
      var cand = cur + sep + w;
      if (slLimpio(cand).length > max && cur.length) { out.push(cur.replace(/\n+$/, "")); cur = w; } else cur = cand;
    }
  }
  if (cur.replace(/\n/g, "").length) out.push(cur.replace(/\n+$/, ""));
  return out;
}
function slSnbt(s) { return "'" + ("" + s).replace(/\\/g, "\\\\").replace(/'/g, "\\'") + "'"; }
function slLibro(titulo, autor, paginas) {
  var TP = Java.type("net.minecraft.nbt.TagParser"), IS = Java.type("net.minecraft.world.item.ItemStack");
  var t = titulo.length > 32 ? titulo.substring(0, 32) : titulo;
  var ps = [];
  for (var i = 0; i < paginas.length && i < 50; i++) ps.push(slSnbt(JSON.stringify({ text: paginas[i] })));
  var s = "{id:\"minecraft:written_book\",Count:1b,tag:{title:" + slSnbt(t) + ",author:" + slSnbt(autor) + ",resolved:1b,generation:0,pages:[" + ps.join(",") + "]}}";
  return IS.m_41712_(TP.m_129359_(s));
}


var ROM = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"];
function slLiterario(b) {
  var pags = ["§0§l" + b.t.toUpperCase() + "\n\n§8§o" + b.s + "\n\n§7" + b.a];
  for (var i = 0; i < b.c.length; i++) {
    var ps = slPaginas("§l" + ROM[i + 1] + ". " + b.c[i][0] + "§r\n\n" + b.c[i][1], 200);
    for (var k = 0; k < ps.length; k++) pags.push(ps[k]);
  }
  return slLibro(b.t, b.a, pags);
}
var B = { fase: 0, huecos: [], h: 0, u: 0, r: 0, paso: 1, log: [], max: 0 };
function slFlush() { var F = Java.type("java.nio.file.Files"), P = Java.type("java.nio.file.Paths"), St = Java.type("java.lang.String"); F.write(P.get("sl_probe_x.txt"), new St(B.log.join("\n")).getBytes("UTF-8")); }
function slSiguiente() {
  var restantes = B.huecos.length - B.h, quedan = LIBROS.length - B.u;
  if (B.u < LIBROS.length && (B.h % B.paso == 0 || restantes <= quedan)) return slLiterario(LIBROS[B.u++]);
  return slLiterario(LIBROS[(B.r++) % 7]); // copias de las cronicas generales
}
var __n = 0;
function tick(e) {
  if (B.fase == 9) return;
  var T = java.lang.System.nanoTime() / 1e6;
  try {
    if (B.fase == 0) {
      B.fase = 1;
      for (var y = SL_Y1; y >= SL_Y0; y--) for (var x = SL_X0; x <= SL_X1; x++) for (var s = 0; s < 6; s++) B.huecos.push([x, y, s]);
      B.paso = Math.max(1, Math.floor(B.huecos.length / LIBROS.length));
      B.log.push("preparado: libros unicos=" + LIBROS.length + " huecos=" + B.huecos.length); slFlush(); return;
    }
    if ((++__n) % 10 != 0) return;
    var lv = e.npc.getWorld().getMCLevel(), BP = Java.type("net.minecraft.core.BlockPos");
    for (var k = 0; k < 6 && B.h < B.huecos.length; k++) {
      var hu = B.huecos[B.h]; var st = slSiguiente(); B.h++;
      var be = lv.m_7702_(new BP(hu[0], hu[1], SL_Z));
      if (be == null) { B.log.push("sin estanteria en " + hu); continue; }
      be.m_6836_(hu[2], st);
    }
    var ms = Math.round(java.lang.System.nanoTime() / 1e6 - T); if (ms > B.max) B.max = ms;
    if (B.h >= B.huecos.length) { B.fase = 9; B.log.push("FIN: colocados=" + B.h + " unicos=" + B.u + "/" + LIBROS.length + " ms_max=" + B.max); slFlush(); }
  } catch (x) { B.fase = 9; B.log.push("ERR en hueco " + B.h + ": " + x); slFlush(); }
}
