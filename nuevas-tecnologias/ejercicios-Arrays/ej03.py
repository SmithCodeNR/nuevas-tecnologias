# 3. SEGUNDO NÚMERO MÁS GRANDE

def ejercicio_3():
    numeros = [15, 8, 22, 22, 4, 17, 15]

    mayor = None
    segundo_mayor = None

    for numero in numeros:
        if mayor is None or numero > mayor:
            segundo_mayor = mayor
            mayor = numero
        elif numero != mayor and (segundo_mayor is None or numero > segundo_mayor):
            segundo_mayor = numero

    print("\nEjercicio 3")
    print("Lista:", numeros)

    if segundo_mayor is None:
        print("No existen al menos dos valores diferentes.")
    else:
        print("Segundo número más grande:", segundo_mayor)