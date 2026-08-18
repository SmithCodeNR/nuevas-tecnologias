#sele pide al usuario cuantos usuarios de agregan
cantidad = int(input("cuantas personas a registrar?"))

# Lista donde se guardarán las personas
personas = []

# Pedir los datos de 4 personas
for i in range(cantidad):
    print("\nPersona", i + 1)

    nombre = input("Ingrese el nombre: ")
    edad = input("Ingrese la edad: ")
    correo = input("Ingrese el correo: ")

    # Crear el diccionario de la persona
    persona = {
        "nombre": nombre,
        "edad": edad,
        "correo": correo
    }

    # Agregar el diccionario a la lista
    personas.append(persona)


# Mostrar todas las personas
print("\n--- Datos de las personas ---")

for persona in personas:
    print("\nNombre:", persona["nombre"])
    print("Edad:", persona["edad"])
    print("Correo:", persona["correo"])
    
print (personas)