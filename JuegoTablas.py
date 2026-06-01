seguir = "S"
while seguir == "S" or seguir == "s":
    print("¿Con cuál tabla desea jugar?")
    tabla = int(input())
    while tabla < 1 or tabla > 20:
        tabla = int(input())
    aciertos = 0
    desaciertos = 0
    for contadorFilas in range(1, 11):
        producto = tabla * contadorFilas
        print("Escriba el resultado de", tabla, "x", contadorFilas)
        respuesta = int(input())
        if respuesta == producto:
            print("Felicitaciones")
            aciertos += 1
        else:
            print("Lo siento, ese no es el resultado")
            print("La respuesta correcta es:", producto)
            desaciertos += 1
    print("Aciertos:", aciertos)
    print("Desaciertos:", desaciertos)
    if aciertos <= 5:
        print("Insuficiente")
    elif aciertos <= 7:
        print("Aceptable")
    elif aciertos <= 9:
        print("Sobresaliente")
    else:
        print("Excelente")
    print("¿Desea volver a jugar [S] o [N]?")
    seguir = input()
    while seguir not in ["S", "s", "N", "n"]:
        seguir = input()