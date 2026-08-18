# 6. ESTUDIANTES EN ACTIVIDADES

def ejercicio_6():
    futbol = {"Ana", "Luis", "Carlos", "Marta", "Pedro"}
    baloncesto = {"Luis", "Marta", "Sofia", "Pedro"}
    natacion = {"Ana", "Carlos", "Sofia", "Juan"}

    tres = futbol & baloncesto & natacion
    exactamente_dos = (futbol & baloncesto) | (futbol & natacion) | (baloncesto & natacion)
    exactamente_dos = exactamente_dos - tres
    solo_futbol = futbol - baloncesto - natacion
    todos = futbol | baloncesto | natacion
    futbol_no_baloncesto = futbol - baloncesto

    print("\nEjercicio 6")
    print("Las tres actividades:", sorted(tres))
    print("Exactamente dos actividades:", sorted(exactamente_dos))
    print("Solamente fútbol:", sorted(solo_futbol))
    print("Todos los estudiantes:", sorted(todos))
    print("Fútbol pero no baloncesto:", sorted(futbol_no_baloncesto))