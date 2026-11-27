import random
from robot import robot

def janken():

    maquina = robot()
    punts_jugador = 0
    punts_robot = 0
    rondes = 0
    opcions = ["pedra", "paper", "tisora"]

    print("\n--- PEDRA, PAPER, TISORA ---")

    
    while True:
        print("1. Primer que arribi a 3 victories")
        print("2. Al millor de 5 rondes")

        mode = input("Selecciona una modalitat: ")

        if mode == "1" or mode == "2":
            break
        else:
            print("Opcio incorrecta.")

    
    while True:
        jugador = input("Pedra, paper o tisora? (en minuscules): ")

        if jugador in opcions:

            jugada_robot = maquina.playing()
            rondes = rondes + 1

            print("El robot ha escollit:", jugada_robot)

            if jugador == jugada_robot:
                print("Empat!")

            elif jugador == "pedra" and jugada_robot == "tisora":
                print("Has guanyat la ronda!")
                punts_jugador = punts_jugador + 1

            elif jugador == "paper" and jugada_robot == "pedra":
                print("Has guanyat la ronda!")
                punts_jugador = punts_jugador + 1

            elif jugador == "tisora" and jugada_robot == "paper":
                print("Has guanyat la ronda!")
                punts_jugador = punts_jugador + 1

            else:
                print("El robot guanya la ronda!")
                punts_robot = punts_robot + 1

            print("Rondes:", rondes)
            print("Jugador:", punts_jugador)
            print("Robot:", punts_robot)

        else:
            print("Jugada incorrecta.")

        
        if mode == "1":
            if punts_jugador == 3 or punts_robot == 3:
                break

        elif mode == "2":
            if rondes == 5:
                break

    
    if punts_jugador > punts_robot:
        print("Has guanyat la partida!")

    elif punts_robot > punts_jugador:
        print("El robot guanya la partida...")

    else:
        print("La partida ha acabat en empat!")


def nana():

    numero_secret = random.randint(1, 100)
    intents = 0

    print("\n--- ENDEVINA EL NUMERO ---")
    print("Endevina un numero entre 1 i 100.")

    while True:
        entrada = input("Introdueix un numero: ")
        valid = True

        
        if entrada == "":
            valid = False

        for caracter in entrada:
            if caracter not in "0123456789":
                valid = False

        if valid == True:
            numero = int(entrada)

            if numero < 1 or numero > 100:
                print("Introdueix un numero entre 1 i 100.")

            else:
                intents = intents + 1

                if numero > numero_secret:
                    print("Massa alt!")

                elif numero < numero_secret:
                    print("Massa baix!")

                else:
                    print("Felicitats! Has endevinat el numero!")
                    print("Nombre d'intents:", intents)
                    break

        else:
            print("Introdueix un numero valid.")