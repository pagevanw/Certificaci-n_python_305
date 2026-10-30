#Creando matriz
matriz=[
    [6,4,1],#Fila 1 x 3 columnas
    [3,9,7] #Fila 2 x 3 columnas
]
#Obteniendo el numero total de filas y columnas.
#filas=len(matriz)
#columnas=len(matriz[0])
#Ciclo externo para los indices de las filas
for i in range(0,2):
    #Ciclo interno para los indices de las columnas
    for j in range(0,3):
        print(f"Posicion[{i}][{j}]={matriz[i][j]}")