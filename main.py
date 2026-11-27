import jocs

while True:
    print("\n--- BENVINGUT/DA A LA MAQUINA ARCADE ---")
    print("1- Jugar a Pedra, Paper, Tisora")
    print("2- Jugar a Endevinar el Numero")
    print("S- Sortir")

    opcio = input("Selecciona una opcio: ")

    if opcio == "1":
        jocs.janken()

    elif opcio == "2":
        jocs.nana()

    elif opcio == "S" or opcio == "s":
        print("Gracies per jugar! Fins aviat!")
        break

    else:
        print("Opcio incorrecta.")