precio="120"
total= precio+30
try:
    int(precio)
    print(f"Precio solicitado: {precio}")
except ValueError:
    print("Escribe solo numeros")
print(f"El total es {total}")