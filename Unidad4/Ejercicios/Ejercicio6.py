"""CREAR UN ARCHIVO Y ABRIRLO ANTES DE ENTAR AL TRY"""
archivo=open("registro.txt","w",encoding="utf-8")
try:
    archivo.write("inicio de la session\n")
finally:
    archivo.close
print(archivo.close)