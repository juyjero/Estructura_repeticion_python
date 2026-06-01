android = 0
ios = 0
while True:
    print("¿Votar por Android?")
    voto = input()
    if voto == "Si" or voto == "si" or voto == "SI":
        android += 1
        print("Se ha seleccionado: Android")
    else:
        print("¿Votar por IOS?")
        voto = input()

        if voto == "Si" or voto == "si" or voto == "SI":
            ios += 1
            print("Se ha seleccionado: IOS")
        else:
            print("Voto no válido")
    print("¿Añadir más votos?")
    voto = input()
    if voto != "Si" and voto != "si" and voto != "SI":
        break
if android > ios:
    print("Android es ganador de la votación")
elif ios > android:
    print("IOS es ganador de la votación")
else:
    print("Empate en la votación")