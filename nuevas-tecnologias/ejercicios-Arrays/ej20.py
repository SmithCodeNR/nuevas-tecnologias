# 20. SISTEMA DE ESTUDIANTES Y CURSOS
def ejercicio_20():
    estudiantes = {
        "E001": {
            "nombre": "Ana",
            "cursos": {
                "Python": 90,
                "Bases de Datos": 85,
                "Inglés": 92
            }
        },
        "E002": {
            "nombre": "Carlos",
            "cursos": {
                "Python": 75,
                "Bases de Datos": 80,
                "Inglés": 70
            }
        }
    }

    while True:
        print("\nEjercicio 20 - MENÚ")
        print("1. Registrar estudiante")
        print("2. Agregar curso")
        print("3. Modificar nota")
        print("4. Calcular promedio de un estudiante")
        print("5. Encontrar estudiante con mejor promedio")
        print("6. Encontrar mejor estudiante de un curso")
        print("7. Mostrar estudiantes que aprobaron todos sus cursos")
        print("8. Mostrar reporte general")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Código del estudiante: ").upper()

            if codigo in estudiantes:
                print("Ese código ya existe.")
            else:
                nombre = input("Nombre del estudiante: ")
                estudiantes[codigo] = {
                    "nombre": nombre,
                    "cursos": {}
                }
                print("Estudiante registrado.")

        elif opcion == "2":
            codigo = input("Código del estudiante: ").upper()

            if codigo in estudiantes:
                curso = input("Nombre del curso: ")
                nota = float(input("Nota: "))

                estudiantes[codigo]["cursos"][curso] = nota
                print("Curso agregado correctamente.")
            else:
                print("Estudiante no encontrado.")
        elif opcion == "3":
            codigo = input("Código del estudiante: ").upper()

            if codigo in estudiantes:
                curso = input("Curso: ")

                if curso in estudiantes[codigo]["cursos"]:
                    nueva_nota = float(input("Nueva nota: "))
                    estudiantes[codigo]["cursos"][curso] = nueva_nota
                    print("Nota modificada.")
                else:
                    print("El estudiante no tiene ese curso.")
            else:
                print("Estudiante no encontrado.")

        elif opcion == "4":
            codigo = input("Código del estudiante: ").upper()

            if codigo in estudiantes:
                cursos = estudiantes[codigo]["cursos"]

                if cursos:
                    promedio = sum(cursos.values()) / len(cursos)
                    print(
                        "Promedio de",
                        estudiantes[codigo]["nombre"],
                        ":",
                        round(promedio, 2)
                    )
                else:
                    print("El estudiante no tiene cursos registrados.")
            else:
                print("Estudiante no encontrado.")

        elif opcion == "5":
            mejor_nombre = None
            mejor_promedio = -1

            for estudiante in estudiantes.values():
                cursos = estudiante["cursos"]

                if cursos:
                    promedio = sum(cursos.values()) / len(cursos)

                    if promedio > mejor_promedio:
                        mejor_promedio = promedio
                        mejor_nombre = estudiante["nombre"]

            if mejor_nombre is not None:
                print("Mejor estudiante:", mejor_nombre)
                print("Promedio:", round(mejor_promedio, 2))
            else:
                print("No hay estudiantes con cursos registrados.")

        elif opcion == "6":
            curso_buscado = input("Curso: ")
            mejor_estudiante = None
            mejor_nota = -1

            for estudiante in estudiantes.values():
                cursos = estudiante["cursos"]

                if curso_buscado in cursos and cursos[curso_buscado] > mejor_nota:
                    mejor_nota = cursos[curso_buscado]
                    mejor_estudiante = estudiante["nombre"]

            if mejor_estudiante is not None:
                print("Mejor estudiante de", curso_buscado, ":", mejor_estudiante)
                print("Nota:", mejor_nota)
            else:
                print("No se encontró el curso.")

        elif opcion == "7":
            print("Estudiantes que aprobaron todos sus cursos:")

            encontrados = False

            for estudiante in estudiantes.values():
                cursos = estudiante["cursos"]

                if cursos and all(nota >= 60 for nota in cursos.values()):
                    print(estudiante["nombre"])
                    encontrados = True

            if not encontrados:
                print("No hay estudiantes que cumplan la condición.")

        elif opcion == "8":
            print("\nREPORTE GENERAL")

            for codigo, estudiante in estudiantes.items():
                cursos = estudiante["cursos"]

                if cursos:
                    promedio = sum(cursos.values()) / len(cursos)
                else:
                    promedio = 0

                print("\nCódigo:", codigo)
                print("Nombre:", estudiante["nombre"])
                print("Cursos:", cursos)
                print("Promedio:", round(promedio, 2))

        elif opcion == "0":
            print("Saliendo del ejercicio 20...")
            break

        else:
            print("Opción inválida.")