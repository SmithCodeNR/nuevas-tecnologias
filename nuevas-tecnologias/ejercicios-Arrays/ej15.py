# 15. HISTORIAL DE MOVIMIENTOS

def ejercicio_15():
    movimientos = [
        ("deposito", 500000),
        ("retiro", 120000),
        ("deposito", 250000),
        ("retiro", 80000),
        ("deposito", 100000)
    ]

    total_depositado = 0
    total_retirado = 0
    mayor_deposito = 0
    mayor_retiro = 0
    cantidad_depositos = 0
    cantidad_retiros = 0

    for tipo, valor in movimientos:
        if tipo == "deposito":
            total_depositado += valor
            cantidad_depositos += 1

            if valor > mayor_deposito:
                mayor_deposito = valor

        elif tipo == "retiro":
            total_retirado += valor
            cantidad_retiros += 1

            if valor > mayor_retiro:
                mayor_retiro = valor

    saldo_final = total_depositado - total_retirado

    print("\nEjercicio 15")
    print("Total depositado:", total_depositado)
    print("Total retirado:", total_retirado)
    print("Saldo final:", saldo_final)
    print("Mayor retiro:", mayor_retiro)
    print("Mayor depósito:", mayor_deposito)
    print("Cantidad de depósitos:", cantidad_depositos)
    print("Cantidad de retiros:", cantidad_retiros)
