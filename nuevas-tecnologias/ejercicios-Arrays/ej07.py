# 7. COMPARACIÓN DE INVENTARIOS

def ejercicio_7():
    inventario_lunes = {"A01", "A02", "A03", "A05", "A07", "A10"}
    inventario_viernes = {"A01", "A03", "A04", "A05", "A08", "A10"}

    permanecieron = inventario_lunes & inventario_viernes
    nuevos = inventario_viernes - inventario_lunes
    desaparecieron = inventario_lunes - inventario_viernes
    todos = inventario_lunes | inventario_viernes
    cambiaron = nuevos | desaparecieron

    print("\nEjercicio 7")
    print("Permanecieron:", sorted(permanecieron))
    print("Nuevos del viernes:", sorted(nuevos))
    print("Desaparecieron:", sorted(desaparecieron))
    print("Todos los productos:", sorted(todos))
    print("Productos que cambiaron:", sorted(cambiaron))
