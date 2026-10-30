carrito=[]
cantidas=int(input("Cuantos productos quiere agregar a tu carrito? "))
for contador in range(cantidas):
    producto=input(f"Ingresa el producto: {contador+1}")
    carrito.append(producto)
print("\n Tu lista de compra es: ")
print(carrito)