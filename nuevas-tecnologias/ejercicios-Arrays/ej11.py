import math
# 11. COORDENADAS EN EL PLANO

def ejercicio_11():
    puntos = [
        (2, 3),
        (-1, 5),
        (4, -2),
        (0, 0),
        (-3, -4)
    ]

    cuadrantes = {
        "I": [],
        "II": [],
        "III": [],
        "IV": []
    }

    ejes = []

    for punto in puntos:
        x, y = punto

        if x == 0 or y == 0:
            ejes.append(punto)
        elif x > 0 and y > 0:
            cuadrantes["I"].append(punto)
        elif x < 0 and y > 0:
            cuadrantes["II"].append(punto)
        elif x < 0 and y < 0:
            cuadrantes["III"].append(punto)
        elif x > 0 and y < 0:
            cuadrantes["IV"].append(punto)

    distancias = {}
    mayor_distancia = -1
    punto_mas_alejado = None

    for punto in puntos:
        distancia = math.sqrt(punto[0] ** 2 + punto[1] ** 2)
        distancias[punto] = distancia

        if distancia > mayor_distancia:
            mayor_distancia = distancia
            punto_mas_alejado = punto

    print("\nEjercicio 11")
    for cuadrante, puntos_cuadrante in cuadrantes.items():
        print("Cuadrante", cuadrante, ":", puntos_cuadrante)

    print("Puntos sobre los ejes:", ejes)
    print("Distancia de cada punto al origen:")
    for punto, distancia in distancias.items():
        print(punto, "->", round(distancia, 2))

    print("Punto más alejado del origen:", punto_mas_alejado)