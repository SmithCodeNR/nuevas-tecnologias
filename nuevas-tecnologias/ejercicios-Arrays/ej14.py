# 14. ORDENAMIENTO PERSONALIZADO

def ejercicio_14():
    estudiantes = [
        ("Ana", 85),
        ("Carlos", 72),
        ("Sofia", 95),
        ("Luis", 85),
        ("Marta", 91)
    ]

    estudiantes_ordenados = sorted(
        estudiantes,
        key=lambda estudiante: (-estudiante[1], estudiante[0])
    )

    print("\nEjercicio 14")
    print("Estudiantes ordenados:")
    for estudiante in estudiantes_ordenados:
        print(estudiante)
