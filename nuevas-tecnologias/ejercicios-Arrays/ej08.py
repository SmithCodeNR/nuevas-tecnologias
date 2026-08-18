import string
# 8. ANÁLISIS DE PALABRAS

def ejercicio_8():
    texto = """
    Python permite trabajar con listas, conjuntos, tuplas y diccionarios.
    Los conjuntos eliminan elementos repetidos y las listas mantienen el orden.
    """

    texto_limpio = texto.lower().translate(str.maketrans("", "", string.punctuation))
    palabras = texto_limpio.split()
    conjunto = set(palabras)

    mayores_6 = {palabra for palabra in conjunto if len(palabra) > 6}

    print("\nEjercicio 8")
    print("Palabras diferentes:", sorted(conjunto))
    print("Cantidad de palabras diferentes:", len(conjunto))
    print("Palabras con más de 6 caracteres:", sorted(mayores_6))