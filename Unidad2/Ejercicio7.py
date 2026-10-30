#El mapa del tesoro
mapa=[
    [".","A",".",".",],
    [".",".",".",".",],
    [".",".",".","X",],
    [".",".",".",".",]
]
filas=len(mapa)
columnas=len(mapa[0])
#Recorriendo la matriz con ciclos anidados
#Ciclo ecterno para manejar filas(i)
for i in range(filas):
    #Ciclo interno para manejar columnas(j)
    for j in range(columnas):
        #Verificamos si encontramos el tesoro
        if mapa[i][j]=="X":#[0][0]==X? [0][1]==X?
            print(f"Tesoro encontardo en la posicion [{i}][{j}]")
        if mapa[i][j]=="A":#[0][0]==X? [0][1]==X?
                    print(f"Tesoro encontardo en la posicion [{i}][{j}]")
        