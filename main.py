import jocs

while True:
    print("\n--- BENVINGUT A LA MAQUINA ARCADE ---")
    print("1- Jugar a Pedra, Paper, Tisora")
    print("2- Jugar a Endevinar el Número")
    print("S- Sortir")

    opcio = input("Selecciona una opció: ").upper()

    if opcio == "1":
        jocs.janken()

    elif opcio == "2":
        jocs.nana()

    elif opcio == "S":
        print("Gràcies per jugar, Fins aviat")
        break

    else:
        print("Opció incorrecta")