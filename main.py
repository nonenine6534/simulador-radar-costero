"""Radar costero simulado: clasifica contactos por zona y cercanía.

Un contacto lejos no preocupa igual que uno dentro de la zona restringida
o acercándose rápido a la costa. Se ordenan las alertas por urgencia.
"""
import math


def distancia_mn(x, y):
    return math.hypot(x, y)


def clasificar(c, alcance=24, radio_restringido=3):
    d = distancia_mn(c["x"], c["y"])
    if d > alcance:
        return "fuera_de_alcance"
    if d <= radio_restringido:
        return "zona_restringida"
    if c.get("velocidad", 0) >= 20:
        return "rapido"
    return "normal"


def alertas(contactos, alcance=24, radio_restringido=3):
    orden = {"zona_restringida": 0, "rapido": 1, "normal": 2, "fuera_de_alcance": 3}
    salida = [{**c, "distancia": round(distancia_mn(c["x"], c["y"]), 2),
               "clase": clasificar(c, alcance, radio_restringido)} for c in contactos]
    return sorted(salida, key=lambda c: (orden[c["clase"]], c["distancia"]))


if __name__ == "__main__":
    contactos = [
        {"nombre": "Pesquero", "x": 2, "y": 1, "velocidad": 6},
        {"nombre": "Carguero", "x": 12, "y": 5, "velocidad": 14},
        {"nombre": "Lancha rapida", "x": 8, "y": -3, "velocidad": 28},
        {"nombre": "Lejano", "x": 30, "y": 10, "velocidad": 10},
    ]
    for c in alertas(contactos):
        print(c["nombre"], c["distancia"], "mn", c["clase"])
