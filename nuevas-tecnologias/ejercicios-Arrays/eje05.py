# 5. ANALIZADOR DE VENTAS
def ejercicio_5():
    ventas = [120, 450, 320, 180, 450, 700, 230, 120, 900]

    total = sum(ventas)
    promedio = total / len(ventas)
    mayor = max(ventas)
    menor = min(ventas)

    dias_mayor = []
    dias_menor = []

    for i, venta in enumerate(ventas):
        if venta == mayor:
            dias_mayor.append(i + 1)
        if venta == menor:
            dias_menor.append(i + 1)

    superiores = [venta for venta in ventas if venta > promedio]

    print("\nEjercicio 5")
    print("Ventas:", ventas)
    print("Venta total:", total)
    print("Promedio:", promedio)
    print("Día(s) con mayor venta:", dias_mayor)
    print("Día(s) con menor venta:", dias_menor)
    print("Días por encima del promedio:", len(superiores))
    print("Ventas superiores al promedio:", superiores)