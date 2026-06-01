num = int(input("Escriba un número entero: "))
if num > 0:
    copiaNumero = num
    contadorCifras = 0
    sumaCifras = 0
    while copiaNumero > 0:
        cifra = copiaNumero % 10
        copiaNumero = copiaNumero // 10
        sumaCifras = sumaCifras + cifra
        contadorCifras = contadorCifras + 1
    print("La cantidad de cifras de:", num)
    print("son:", contadorCifras)
    print("La sumatoria es:", sumaCifras)
else:
    print("No es un número positivo")