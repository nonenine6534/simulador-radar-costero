from main import alertas, clasificar, distancia_mn
assert round(distancia_mn(3, 4), 2) == 5.0
assert clasificar({"x": 2, "y": 1, "velocidad": 6}) == "zona_restringida"
assert clasificar({"x": 8, "y": -3, "velocidad": 28}) == "rapido"
assert clasificar({"x": 30, "y": 10, "velocidad": 10}) == "fuera_de_alcance"
assert alertas([{"nombre": "A", "x": 12, "y": 5, "velocidad": 10},
                {"nombre": "B", "x": 1, "y": 1, "velocidad": 5}])[0]["nombre"] == "B"
print("5 pruebas OK")
