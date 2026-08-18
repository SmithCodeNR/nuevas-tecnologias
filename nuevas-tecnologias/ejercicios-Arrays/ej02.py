# 2. ROTACIÓN DE UNA LISTA

def ejercicio_2():
    lista = [10, 20, 30, 40, 50]
    k = 2

    k = k % len(lista)
    resultado = lista[-k:] + lista[:-k] if k != 0 else lista[:]

    print("\nEjercicio 2")
    print("Lista original:", lista)
    print("k =", k)
    print("Resultado:", resultado)