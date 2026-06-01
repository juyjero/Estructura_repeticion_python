num = int(input("Ingrese el número para el factorial: "))
if num < 0:
    print("No se puede calcular el factorial")
else:
    factorial = 1
    inferiores = 1
    while inferiores <= num:
        factorial = factorial * inferiores
        inferiores = inferiores + 1
    print("Factorial de", num, "es:", factorial)
    factorial = 1
    inferiores = 1
    while inferiores <= num:
        factorial = factorial * inferiores
        inferiores = inferiores + 1
    print("Factorial de", num, "es:", factorial)