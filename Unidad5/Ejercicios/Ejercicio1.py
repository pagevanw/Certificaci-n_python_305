import io
with io.StringIO() as registro:
    registro.write("Ana\n")
    registro.write("Soobin\n")
    registro.seek(0)
    contenido=registro.read()
with io.open("Asistencia_io.txt","w", encoding="utf-8") as archivo:
    archivo.write(contenido)
print(contenido, end="")