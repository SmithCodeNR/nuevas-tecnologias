import string
# 18. CONTADOR AVANZADO DE PALABRAS

def ejercicio_18():
    texto = "python es facil y python es poderoso"

    texto_limpio = texto.lower().translate(str.maketrans("", "", string.punctuation))
    palabras = texto_limpio.split()

    contador = {}

    for palabra in palabras:
        if palabra in contador:
            contador[palabra] += 1
        else:
            contador[palabra] = 1

    palabra_mas_frecuente = max(contador, key=contador.get)
    palabras_una_vez = [palabra for palabra, cantidad in contador.items() if cantidad == 1]

    ordenadas = sorted(contador.items(), key=lambda elemento: (-elemento[1], elemento[0]))

    print("\nEjercicio 18")
    print("Contador:", contador)
    print("Palabra más frecuente:", palabra_mas_frecuente, "-", contador[palabra_mas_frecuente])
    print("Palabras que aparecen una sola vez:", palabras_una_vez)
    print("Palabras ordenadas por frecuencia:")
    for palabra, cantidad in ordenadas:
        print(palabra, ":", cantidad)