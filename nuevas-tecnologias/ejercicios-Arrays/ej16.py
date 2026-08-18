# 16. SISTEMA DE CALIFICACIONES

def ejercicio_16():
    notas = {
        "Ana": [85, 90, 78],
        "Carlos": [70, 65, 80],
        "Sofia": [95, 92, 98],
        "Luis": [60, 75, 68]
    }

    promedios = {}
    aprobados = {}

    for estudiante, calificaciones in notas.items():
        promedio = sum(calificaciones) / len(calificaciones)
        promedios[estudiante] = promedio

        if promedio >= 60:
            aprobados[estudiante] = calificaciones

    estudiante_mayor = max(promedios, key=promedios.get)
    estudiante_menor = min(promedios, key=promedios.get)

    print("\nEjercicio 16")
    print("Promedios:")
    for estudiante, promedio in promedios.items():
        print(estudiante, ":", round(promedio, 2))

    print("Promedio más alto:", estudiante_mayor, "-", round(promedios[estudiante_mayor], 2))
    print("Promedio más bajo:", estudiante_menor, "-", round(promedios[estudiante_menor], 2))
    print("Estudiantes aprobados:", aprobados)
    print("Cantidad de aprobados:", len(aprobados))
    print("Cantidad de reprobados:", len(notas) - len(aprobados))