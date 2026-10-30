#Creando un diccionario en python
persona={
    "nombre":"Samari",
    "edad":17,
    "profesion":"Ingeniria",
    "estudiante":False
}
print(persona)
#Accediendo a un valor en especifico
print(persona["nombre"])
print(persona["edad"])
#Se puede usar el metodo .get()
#Es util or que no da error si la clave no existe
print(persona.get("nombre"))
#Modificar un valor existente
persona["edad"]=20
print(persona.get("edad"))
#Agregar un par (clave:valor)
persona["ciudad"]="Estacion 9 tres cuartos"
print(persona)
#Recorrer un diccionario con un bucle
for clave,valor in persona.items():
    print(f"{clave}:{valor}")