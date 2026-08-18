# 4. PARES CON SUMA DETERMINADA

def ejercicio_4():
    numeros = [4, 7, 1, 9, 3, 6]
    objetivo = 10

    pares = []

    for i in range(len(numeros)):
        for j in range(i + 1, len(numeros)):
            if numeros[i] + numeros[j] == objetivo:
                pares.append((numeros[i], numeros[j]))

    print("\nEjercicio 4")
    print("Números:", numeros)
    print("Objetivo:", objetivo)
    print("Pares encontrados:", pares)