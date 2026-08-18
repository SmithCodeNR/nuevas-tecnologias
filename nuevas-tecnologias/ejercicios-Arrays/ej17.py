# 17. INVENTARIO CON DICCIONARIOS ANIDADOS

def ejercicio_17():
    inventario = {
        "A001": {"nombre": "Teclado", "precio": 85000, "stock": 10},
        "A002": {"nombre": "Mouse", "precio": 45000, "stock": 25},
        "A003": {"nombre": "Monitor", "precio": 750000, "stock": 4},
        "A004": {"nombre": "Webcam", "precio": 180000, "stock": 7}
    }

    while True:
        print("\nEjercicio 17 - MENÚ")
        print("1. Consultar producto")
        print("2. Actualizar stock")
        print("3. Cambiar precio")
        print("4. Mostrar productos con stock bajo")
        print("5. Calcular valor total del inventario")
        print("6. Agregar producto")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Código del producto: ").upper()

            if codigo in inventario:
                print(inventario[codigo])
            else:
                print("Producto no encontrado.")

        elif opcion == "2":
            codigo = input("Código del producto: ").upper()

            if codigo in inventario:
                nuevo_stock = int(input("Nuevo stock: "))
                inventario[codigo]["stock"] = nuevo_stock
                print("Stock actualizado.")
            else:
                print("Producto no encontrado.")

        elif opcion == "3":
            codigo = input("Código del producto: ").upper()

            if codigo in inventario:
                nuevo_precio = float(input("Nuevo precio: "))
                inventario[codigo]["precio"] = nuevo_precio
                print("Precio actualizado.")
            else:
                print("Producto no encontrado.")

        elif opcion == "4":
            print("Productos con stock bajo:")
            encontrados = False

            for codigo, producto in inventario.items():
                if producto["stock"] < 5:
                    print(codigo, "-", producto["nombre"], "-", producto["stock"], "unidades")
                    encontrados = True

            if not encontrados:
                print("No hay productos con stock bajo.")

        elif opcion == "5":
            total = 0

            for producto in inventario.values():
                total += producto["precio"] * producto["stock"]

            print("Valor total del inventario:", total)

        elif opcion == "6":
            codigo = input("Nuevo código: ").upper()

            if codigo in inventario:
                print("Ese código ya existe.")
            else:
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock: "))

                inventario[codigo] = {
                    "nombre": nombre,
                    "precio": precio,
                    "stock": stock
                }

                print("Producto agregado correctamente.")

        elif opcion == "0":
            print("Saliendo del ejercicio 17...")
            break

        else:
            print("Opción inválida.")