num = int(input("Escriba el número a analizar: "))
contadorCifras = 0
copiaNumero = num
while copiaNumero > 0:
    cifra = copiaNumero % 10
    copiaNumero = copiaNumero // 10
    contadorCifras += 1
sumaCifras = 0
copiaNumero = num
while copiaNumero > 0:
    cifra = copiaNumero % 10
    copiaNumero = copiaNumero // 10
    sumaCifras += cifra ** contadorCifras
if num == sumaCifras:
    print(num, "es un número de Armstrong.")
else:
    print(num, "no es un número de Armstrong.")