"""Eliminar un borrado y avisar si el archivo no existe"""
import os #Permite eliminar un archivo con os .remove()
try:
    #Buscar el archivo en la carpeta de trabajo e intertar eliminarlo
    os.remove("asistentes.txt")
except FileExistsError:
    #Si python no encuentra el archivo, muestra este aviso
    print("El archivo no existe")
    