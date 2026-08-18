# 1. ELIMINAR DUPLICADOS CONSERVANDO EL ORDEN
def ejercicio_1():
    numeros = [4, 2, 4, 7, 2, 9, 7, 1]

    sin_duplicados = []

    for numero in numeros:
        if numero not in sin_duplicados:
            sin_duplicados.append(numero)

    print("\nEjercicio 1")
    print("Lista original:", numeros)
    print("Sin duplicados:", sin_duplicados)