# 10. CONTROL DE ACCESO

def ejercicio_10():
    usuarios_activos = {"ana", "carlos", "sofia", "pedro", "maria"}
    usuarios_admin = {"ana", "sofia"}
    usuarios_bloqueados = {"pedro", "maria"}

    pueden_ingresar = usuarios_activos - usuarios_bloqueados
    administradores_habilitados = usuarios_admin & pueden_ingresar
    administradores_bloqueados = usuarios_admin & usuarios_bloqueados

    print("\nEjercicio 10")
    print("Pueden ingresar:", sorted(pueden_ingresar))
    print("Administradores habilitados:", sorted(administradores_habilitados))
    print("Administradores bloqueados:", sorted(administradores_bloqueados))

    usuario = input("Ingrese un usuario para consultar: ").lower()

    if usuario in pueden_ingresar:
        print("El usuario puede ingresar.")
    else:
        print("El usuario no puede ingresar.")