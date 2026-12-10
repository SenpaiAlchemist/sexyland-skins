# -*- coding: utf-8 -*-
from gen import *
import json
def T(t): return {"text": t, "color": "black"}
L = book("Informe de Lectura N.14", "Arcano Cassian", [
    P(H("INFORME DE\nLECTURA N.º 14", "dark_aqua"), C("Anomalías de Contención\n\n", "dark_aqua", True), I("Arcano Cassian\nCopia de archivo — Acceso restringido\n\n"), C("CLASIFICACIÓN: RESERVADO", "dark_red", True)),
    P(C("I. Estado del anexo de contención\n\n", "dark_aqua", True), "Se registra un desvío sostenido en la estabilidad de las barreras del anexo clausurado."),
    P("Los trazados de contención no presentan un corte limpio por impacto externo, sino una ", C("fatiga progresiva", "dark_red"), " acompañada de picos irregulares en la densidad etérica."),
    P("El margen de tolerancia previsto en los planos originales ", C("ha sido superado", "dark_red", True), "."),
    P(C("II. Discrepancia en los registros\n\n", "dark_aqua", True), "Al cotejar las anotaciones de campo de Xoch con las lecturas del archivo principal, se detectan ", C("omisiones y alteraciones", "dark_red"), " en los intervalos de medición."),
    P("Parte de las hojas correspondientes al periodo de saturación han sido retiradas o sustituidas por anotaciones inconsistentes."),
    P("Atribuir el incidente a un simple error operativo en los márgenes ", C("resulta insuficiente", "dark_red", True), " ante la coherencia del desvío."),
    P(C("III. Comportamiento de las entidades residuales\n\n", "dark_aqua", True), "Las criaturas manifestadas en torno al foco presentan una agresividad desordenada y una resistencia anómala a las medidas habituales de disipación."),
    P("No actúan como meras bestias errantes: su concentración ", C("sigue las líneas de mayor tensión", "dark_red"), " donde la contención ha perdido firmeza."),
    P(C("IV. Directriz operativa\n\n", "dark_aqua", True), "Mantener el perfil bajo ante la Corona y la Catedral. Ejecutar la limpieza del foco y la recuperación de núcleos y matrices antes de que la inestabilidad proyecte señales fuera del perímetro."),
    P("Todo movimiento no autorizado dentro de los registros queda ", C("bajo observación directa", "dark_red", True), ".\n\n\n", C("— A. Cassian\nCustodio de Registros", "dark_aqua"), I("\n\nVerificado: ____________\n(pendiente de segunda firma)")),
], "Informe de Lectura N.º 14 — Anomalías de Contención", "dark_aqua", ["Arcano Cassian.", "Copia de archivo — Acceso restringido."])
json.dump({"l": L}, open(OUT + "/torre/informe14.json", "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
