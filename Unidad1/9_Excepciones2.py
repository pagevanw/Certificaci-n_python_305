try:
 numero1=int(input("Ingresa el primer numero: "))
 numero2=int(input("Ingresa el segundo numero: "))
 resultado=numero1/numero2
except ValueError:
 print("SOLO INTRODUCE NUMEROS")
except ZeroDivisionError:
 print("DIVISION ENTRE CERO")
else:
 print("El resultado es:", resultado)
finally:
 print(("Programa finalizado"))