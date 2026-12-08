def mostrar_pares(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            print(numero)
    print("Revisión terminada")          
mostrar_pares([2, 3, 5, 8, 10, 14, 15])