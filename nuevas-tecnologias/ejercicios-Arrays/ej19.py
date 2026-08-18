# 19. REGISTRO DE VENTAS

def ejercicio_19():
    ventas = [
        {"vendedor": "Ana", "producto": "Laptop", "cantidad": 2, "total": 5000000},
        {"vendedor": "Luis", "producto": "Mouse", "cantidad": 5, "total": 225000},
        {"vendedor": "Ana", "producto": "Monitor", "cantidad": 3, "total": 2250000},
        {"vendedor": "Carlos", "producto": "Laptop", "cantidad": 1, "total": 2500000},
        {"vendedor": "Luis", "producto": "Teclado", "cantidad": 4, "total": 340000}
    ]

    total_por_vendedor = {}
    cantidad_total_productos = 0
    ingresos_por_producto = {}
    ventas_por_vendedor = {}

    total_general = 0

    for venta in ventas:
        vendedor = venta["vendedor"]
        producto = venta["producto"]
        cantidad = venta["cantidad"]
        total = venta["total"]

        total_por_vendedor[vendedor] = total_por_vendedor.get(vendedor, 0) + total
        cantidad_total_productos += cantidad
        ingresos_por_producto[producto] = ingresos_por_producto.get(producto, 0) + total
        total_general += total

        if vendedor not in ventas_por_vendedor:
            ventas_por_vendedor[vendedor] = []

        ventas_por_vendedor[vendedor].append(venta)

    producto_mayores_ingresos = max(ingresos_por_producto, key=ingresos_por_producto.get)
    vendedor_mayores_ventas = max(total_por_vendedor, key=total_por_vendedor.get)
    promedio_venta = total_general / len(ventas)

    print("\nEjercicio 19")
    print("Total vendido por vendedor:", total_por_vendedor)
    print("Cantidad total de productos vendidos:", cantidad_total_productos)
    print(
        "Producto con mayores ingresos:",
        producto_mayores_ingresos,
        "-",
        ingresos_por_producto[producto_mayores_ingresos]
    )
    print(
        "Vendedor con mayores ventas:",
        vendedor_mayores_ventas,
        "-",
        total_por_vendedor[vendedor_mayores_ventas]
    )
    print("Promedio de valor por venta:", promedio_venta)
    print("Ventas agrupadas por vendedor:")

    for vendedor, lista_ventas in ventas_por_vendedor.items():
        print(vendedor, ":", lista_ventas)