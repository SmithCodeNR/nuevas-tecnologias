import math
# 13. DISTANCIA ENTRE CIUDADES

def ejercicio_13():
    ciudades = [
        ("Bogotá", 4.7110, -74.0721),
        ("Medellín", 6.2442, -75.5812),
        ("Cali", 3.4516, -76.5320),
        ("Cartagena", 10.3910, -75.4794)
    ]

    nombre_1 = input("Ingrese la primera ciudad: ").strip().lower()
    nombre_2 = input("Ingrese la segunda ciudad: ").strip().lower()

    ciudad_1 = None
    ciudad_2 = None

    for ciudad in ciudades:
        if ciudad[0].lower() == nombre_1:
            ciudad_1 = ciudad
        if ciudad[0].lower() == nombre_2:
            ciudad_2 = ciudad

    print("\nEjercicio 13")

    if ciudad_1 is None or ciudad_2 is None:
        print("Una o ambas ciudades no existen en la lista.")
        return

    latitud = ciudad_2[1] - ciudad_1[1]
    longitud = ciudad_2[2] - ciudad_1[2]

    distancia = math.sqrt(latitud ** 2 + longitud ** 2)

    print("Distancia aproximada entre", ciudad_1[0], "y", ciudad_2[0], ":", round(distancia, 4))