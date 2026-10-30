#Cadenas y contenacion(+)
Cadena1=' Hola '
Cadena2=" Mundo "
Multilinea=""" Esto es una cadena
de varias lineas """
print(Cadena1 + Cadena2 + Multilinea)
#Cadena y repeticion
eco="JA"*7
print(eco)
#Cambiar una cadena minuscula a mayuscula
tu_nombre='xxVanessa'
print(tu_nombre.upper())
#Cambiar una cadena de mayuscula a minuscula
tu_nombre='Vanessa'
print(tu_nombre.lower())
#Remplazar texto en una cadena
frase="Me gusta programacion"
print(frase.replace("programacion","matematicas"))
#Formato de contatenar cadenas (F-String)
edad=16
Nombre="Vane"
mensaje=f"Hola, me llamo {Nombre} y tengo\n {edad} anos"
print(mensaje)
#Contar los caracteres de una cadena
texto= "Felicidades por aun ser un leopardo cecytem"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#Comprobar si un texto contiene una palabra
oracion="Aprender python es divertido"
if "Java" in oracion:
    print("Encontrado")
else:
    print('No esta')
#Validar contenido de una cadena
ncadena="553"
print(ncadena.isalpha())#El texto es texto == True
print(ncadena.isdigit())#El texto lleva numeros == False
