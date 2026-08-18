 # vamos a calcular los clientes de VANTI
cantidad_clientes = int(input("¿Cuántos clientes desea registrar?: "))
 # Lista donde vamos a guardar todos los clientes
clientes = []
for i in range(cantidad_clientes):
    print("\n--- CLIENTE", i + 1, "---")
    numero_cuenta = int(input("Número de cuenta (6 dígitos): "))
    estrato = int(input("Estrato socioeconómico (1-6): "))
    tipo_servicio = int(input("Tipo de servicio:\n 1-Doméstico\n 2-Comercial\n 3-Industrial\n Seleccione uno: "))
    consumo = float(input("Consumo de gas en m3: "))
    # Tarifa dependiendo del consumo
    if consumo < 35:
        tarifa = 545
    elif consumo <= 75:
        tarifa = 600
    elif consumo <= 144:
        tarifa = 750
    else:
        tarifa = 803
    valor_consumo = consumo * tarifa
    # Cargo fijo dependiendo del estrato
    if estrato == 1 or estrato == 2:
        cargo_fijo = 15700
    elif estrato == 3 or estrato == 4:
        cargo_fijo = 20200
    elif estrato == 5 or estrato == 6:
        cargo_fijo = 34075
    else:
        cargo_fijo = 0
        print("Estrato inválido")
    # Subtotal
    subtotal = cargo_fijo + valor_consumo
    # Cargo adicional dependiendo del servicio
    if tipo_servicio == 1:
        cargo_adicional = subtotal * 0.40
    elif tipo_servicio == 2:
        cargo_adicional = subtotal * 0.55
    elif tipo_servicio == 3:
        cargo_adicional = subtotal * 0.70
    else:
        cargo_adicional = 0
        print("Tipo de servicio inválido")
    total_consumo = subtotal + cargo_adicional
    # Descuento
    if tipo_servicio == 1 and consumo <= 30:
        descuento = total_consumo * 0.25
    elif tipo_servicio == 2 and consumo >= 30 and consumo <= 75:
        descuento = total_consumo * 0.17
    elif tipo_servicio == 3:
        descuento = total_consumo * 0.07
    else:
        descuento = 0
    # Total a pagar
    total_pagar = total_consumo - descuento
    # aqui se crea un diccionario para poder almacenar a los cluentes
    cliente = {
        "numero_cuenta": numero_cuenta,
        "estrato": estrato,
        "tipo_servicio": tipo_servicio,
        "consumo": consumo,
        "tarifa": tarifa,
        "valor_consumo": valor_consumo,
        "cargo_fijo": cargo_fijo,
        "subtotal": subtotal,
        "cargo_adicional": cargo_adicional,
        "descuento": descuento,
        "total_pagar": total_pagar
    }
    # Guardamos el diccionario en la lista
    clientes.append(cliente)
    # Mostrar factura
    print("\n========== FACTURA ==========")
    print("Número de cuenta:", numero_cuenta)
    print("Estrato:", estrato)
    print("Tipo de servicio:", tipo_servicio)
    print("Consumo:", consumo, "m3")
    print("Tarifa por m3: $", tarifa)
    print("Valor por consumo: $", valor_consumo)
    print("Cargo fijo: $", cargo_fijo)
    print("Cargo adicional: $", cargo_adicional)
    print("Descuento: $", descuento)
    print("TOTAL A PAGAR: $", total_pagar)
    print("==============================")
# MOSTRAR TODOS LOS CLIENTES
print("\n\n====== CLIENTES REGISTRADOS ======")
for cliente in clientes:
    print(cliente)
   
   
#ahora vamos con el segundo ejercicio
#aqui vamos a analizar las notas de 25 alumnos

cantidad_alumnos = 25

suma_informatica = 0
aprobados_matematicas = 0
mayor_estadistica = 0
menor_informatica = 5

# Lista donde vamos a guardar todos los alumnos
alumnos = []

for i in range(cantidad_alumnos):

    print("\n--- ALUMNO", i + 1, "---")

    matematicas = float(input("Nota de Matemáticas: "))
    estadistica = float(input("Nota de Estadística: "))
    informatica = float(input("Nota de Informática: "))

    # CALCULAR PROMEDIO DE INFORMÁTICA

    suma_informatica = suma_informatica + informatica

    # CONTAR APROBADOS DE MATEMÁTICAS

    if matematicas >= 3.0:
        aprobados_matematicas = aprobados_matematicas + 1

    # BUSCAR NOTA MAYOR DE ESTADÍSTICA

    if estadistica > mayor_estadistica:
        mayor_estadistica = estadistica

    # BUSCAR NOTA MÁS BAJA DE INFORMÁTICA

    if informatica < menor_informatica:
        menor_informatica = informatica

    # CREAR DICCIONARIO DEL ALUMNO

    alumno = {
        "matematicas": matematicas,
        "estadistica": estadistica,
        "informatica": informatica
    }

    # Guardamos el diccionario en la lista
    alumnos.append(alumno)

# CALCULAR EL PROMEDIO

promedio_informatica = suma_informatica / cantidad_alumnos

# MOSTRAR RESULTADOS

print("\n========== RESULTADOS ==========")
print("Promedio de Informática:", promedio_informatica)
print("Aprobados en Matemáticas:", aprobados_matematicas)
print("Nota mayor de Estadística:", mayor_estadistica)
print("Nota más baja de Informática:", menor_informatica)
print("================================")

# MOSTRAR TODOS LOS ALUMNOS

print("\n====== ALUMNOS REGISTRADOS ======")

for alumno in alumnos:
    print(alumno)