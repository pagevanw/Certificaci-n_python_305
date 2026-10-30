promedio=[9,6,8,7,10]
#1.Encontrar el promedio mas bajo usando un ciclo for
#Suponemos inicialmente que el promedio mas bajo
promedio_bajo=promedio[0]
promedio_alto=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador
    elif contador>promedio_alto:
            promedio_alto=contador
print(promedio_bajo)
print(promedio_alto)