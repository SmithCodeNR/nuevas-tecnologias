# ejercicio 1 
n = int(input("Ingrese un número entero positivo: "))

suma = n * (n + 1) / 2

print(f"La suma es: {suma}")

#ejercicio 2 

payasos = int(input("Ingrese el número de payasos vendidos: "))
munecas = int(input("Ingrese el número de muñecas vendidas: "))

peso_payasos = payasos * 112
peso_munecas = munecas * 75

peso_total = peso_payasos + peso_munecas

print("El peso total del paquete es:", peso_total, "gramos")

#ejercicio 3

dinero = float(input("Ingrese la cantidad de dinero depositada: "))

año1 = dinero * 1.04
año2 = año1 * 1.04
año3 = año2 * 1.04

print(f"Después del primer año: {año1:.2f}")
print(f"Después del segundo año: {año2:.2f}")
print(f"Después del tercer año: {año3:.2f}")

# ejercicio 4

numero = int(input("Ingrese un número entre 1 y 255: "))

binario = bin(numero)

print(f"El número en binario es: {binario[2:]}")

#ejercicio 5

tipo = input("Ingrese el tipo de huevo (A, AA o AAA): ")
cantidad = int(input("Ingrese la cantidad de huevos: "))

if tipo == "A":
    precio = 600
elif tipo == "AA":
    precio = 650
else:
    precio = 700

total = cantidad * precio

print(f"El total de la compra es: ${total}")

# ejercicio  6
valor = float(input("Ingrese el valor del giro: "))
ciudad = input("¿Es una ciudad capital? (si/no): ")
frecuente = input("¿El cliente es frecuente? (si/no): ")

if valor <= 50000:
    tarifa = 4700

elif valor <= 100000:
    tarifa = 6000

elif valor <= 150000:
    if ciudad == "si":
        tarifa = 7500
    else:
        tarifa = 8200

elif valor <= 200000:
    if ciudad == "si":
        tarifa = 8300
    else:
        tarifa = 9000

elif valor <= 250000:
    if ciudad == "si":
        tarifa = 8900
    else:
        tarifa = 9600

elif valor <= 300000:
    if ciudad == "si":
        tarifa = 9400
    else:
        tarifa = 10100

elif valor <= 350000:
    if ciudad == "si":
        tarifa = 9900
    else:
        tarifa = 10600

elif valor <= 400000:
    if ciudad == "si":
        tarifa = 10400
    else:
        tarifa = 11100

else:
    tarifa = valor * 0.026

    if ciudad != "si":
        tarifa = tarifa + 700

if frecuente == "si":
    if valor > 300000:
        tarifa = tarifa * 0.955
    else:
        tarifa = tarifa * 0.98

print(f"El valor del envío es: ${tarifa:.2f}")

# ejercicio 7

n = int(input("Ingrese el valor de N: "))
x = float(input("Ingrese el valor de X: "))

suma = 0

for i in range(2, n + 1, 2):
    termino = x ** i / i
    suma = suma + termino

print(f"El resultado de la serie es: {suma}")

# ejercicio 8

ajedrez = 0
atletismo = 0
futbol = 0
gimnasia = 0
natacion = 0

for i in range(400):
    deporte = input("Ingrese el deporte (Ajedrez, Atletismo, Fútbol, Gimnasia, Natación): ")

    if deporte == "Ajedrez":
        ajedrez += 1

    elif deporte == "Atletismo":
        atletismo += 1

    elif deporte == "Fútbol":
        futbol += 1

    elif deporte == "Gimnasia":
        gimnasia += 1

    elif deporte == "Natación":
        natacion += 1

print("Ajedrez:", ajedrez)
print("Atletismo:", atletismo)
print("Fútbol:", futbol)
print("Gimnasia:", gimnasia)
print("Natación:", natacion)

# ejercicio 9 

clave = "1234"
intentos = 0

while intentos < 3:
    contraseña = input("Ingrese la contraseña: ")

    if contraseña == clave:
        print("Acceso concedido")
        break
    else:
        intentos += 1
        print("Acceso Denegado")

if intentos == 3:
    print("Alerta, intruso")

# ejercicio 10 

pares = 0

while True:
    numero = int(input("Ingrese un número: "))

    if numero % 2 == 0:
        pares += 1
    else:
        break

print(f"Cantidad de números pares ingresados: {pares}")