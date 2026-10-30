carrito=[]
n_productos=int(input("Ingresa el numero de producto: "))
for i in range(n_productos):
    producto=input("Ingresa rl producto al carrito: ")
    carrito.append(producto)
print("Lista creada correctamente")
carrito[0]="Barritas"
print(f"Tu carrito contirme {carrito}")