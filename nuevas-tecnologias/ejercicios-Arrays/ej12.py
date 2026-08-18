# 12. REGISTRO DE PRODUCTOS

def ejercicio_12():
    productos = [
        ("P001", "Teclado", 85000, 12),
        ("P002", "Mouse", 45000, 20),
        ("P003", "Monitor", 750000, 5),
        ("P004", "Audifonos", 120000, 8)
    ]

    valor_total = 0
    producto_mayor_precio = productos[0]
    producto_mayor_cantidad = productos[0]
    productos_mayor_500000 = []
    mayor_valor_inventario = -1
    producto_mayor_valor = None

    for producto in productos:
        codigo, nombre, precio, cantidad = producto
        valor = precio * cantidad

        valor_total += valor

        if precio > producto_mayor_precio[2]:
            producto_mayor_precio = producto

        if cantidad > producto_mayor_cantidad[3]:
            producto_mayor_cantidad = producto

        if valor > 500000:
            productos_mayor_500000.append(producto)

        if valor > mayor_valor_inventario:
            mayor_valor_inventario = valor
            producto_mayor_valor = producto

    print("\nEjercicio 12")
    print("Valor total del inventario:", valor_total)
    print("Producto con mayor precio:", producto_mayor_precio)
    print("Producto con mayor cantidad:", producto_mayor_cantidad)
    print("Productos cuyo valor supera $500.000:", productos_mayor_500000)
    print(
        "Mayor valor total de inventario:",
        producto_mayor_valor[0],
        "-",
        producto_mayor_valor[1],
        "->",
        mayor_valor_inventario
    )