# -*- coding: utf-8 -*-
from gen import *
import json
L = book("Sobre la Falsa Calma", "???", [
    P(H("SOBRE LA\nFALSA CALMA DE\nLA CONTENCIÓN", "dark_aqua"), I("Sin firma.\nEn la última hoja, medio sello de archivo de la Torre, cortado a cuchillo.")),
    P(C("I. El error de creer que el muro es eterno\n\n", "dark_aqua", True), "Quien mira desde los patios de Valdoria cree que los muros de La Alta Concordia son sólidos como el hierro antiguo."),
    P("No ven las grietas finas que se abren cuando la presión sube en silencio, ni escuchan el zumbido de las cámaras cuando un cálculo se queda corto ", C("por un grado", "dark_red"), "."),
    P("Un sello no es una prisión definitiva; es un ", C("pulso sostenido a fuerza de disciplina", "dark_aqua"), ". Y todo pulso, tarde o temprano, encuentra un punto de fatiga."),
    P(C("II. Tinta, ceniza y chivos expiatorios\n\n", "dark_aqua", True), "Más peligrosa que una criatura nacida del desorden es ", C("la mano que altera el registro", "dark_red"), " para ocultar su propio paso."),
    P("Cuando las hojas faltan y las lecturas mienten, el peligro deja de estar solo en los márgenes: ", C("se sienta entre los estantes", "dark_red", True), "."),
    P("Culpar a quien trabaja en el barro es un recurso viejo y cómodo, pero no apaga el foco que sigue ardiendo fuera de los mapas."),
    P(C("III. La respuesta de la piedra\n\n", "dark_aqua", True), C("Vaelen Thorne", "dark_purple"), " no perdona la fisura ni admite que la Torre parezca débil ante la Corona o la Catedral."),
    P("Cuando llega la orden de purgar un umbral, no se buscan discursos: se busca cortar el avance antes de que el rumor cruce las murallas."),
    P(C("IV. Lo que queda sin responder\n\n", "dark_aqua", True), "A veces se limpia el foco, se recuperan los fragmentos y el archivo vuelve a parecer ordenado."),
    P("Pero si alguien logró colarse en las medidas de contención sin dejar el rastro habitual...\n\n", C("¿qué estaba probando exactamente antes de que lo vieran?", "dark_red", True)),
], "Sobre la Falsa Calma de la Contención", "dark_aqua", ["Sin firma.", "Medio sello de archivo de la Torre, cortado a cuchillo."])
json.dump({"l": L}, open(OUT + "/torre/falsa_calma.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
