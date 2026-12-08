import sys
if len(sys.argv) !=3:
    sys.exit("Uso: python Practica2.py NUMERO")
a= int(sys.argv[1])
b= int(sys.argv[2])
print(f"La suma de los numero es:",a+b)
