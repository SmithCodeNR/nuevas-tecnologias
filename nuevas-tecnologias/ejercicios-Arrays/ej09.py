# 9. INTERESES COMUNES

def ejercicio_9():
    ana = {"python", "fotografia", "viajes", "musica", "lectura"}
    carlos = {"python", "futbol", "viajes", "cine", "musica"}
    sofia = {"python", "fotografia", "cine", "musica", "arte"}

    comunes = ana & carlos & sofia
    exclusivos_ana = ana - carlos - sofia
    ana_carlos_no_sofia = (ana & carlos) - sofia
    todos = ana | carlos | sofia

    exactamente_dos = (
        ((ana & carlos) - sofia)
        | ((ana & sofia) - carlos)
        | ((carlos & sofia) - ana)
    )

    print("\nEjercicio 9")
    print("Intereses de los tres:", sorted(comunes))
    print("Exclusivos de Ana:", sorted(exclusivos_ana))
    print("Ana y Carlos, pero no Sofia:", sorted(ana_carlos_no_sofia))
    print("Todos los intereses:", sorted(todos))
    print("Intereses de exactamente dos personas:", sorted(exactamente_dos))