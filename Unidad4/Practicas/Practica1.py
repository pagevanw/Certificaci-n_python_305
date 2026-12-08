try:
 numero1=int(input("Ingresa el primer numero: "))
 numero2=int(input("Ingresa el segundo numero: "))
 suma=numero1+numero2
 resta=numero1-numero2
 division=numero1/numero2
 multiplicacion=numero1*numero2
except ValueError:
 print("SOLO INTRODUCE NUMEROS")
except ZeroDivisionError:
 print("DIVISION ENTRE CERO")
else:
 print("El resultado de la suma es:",suma )
 print("El resultado de la resta es:",resta )
 print("El resultado de la division es:",division )
 print("El resultado de la multiplicacion es:",multiplicacion)
finally:
 print(("Programa finalizado"))