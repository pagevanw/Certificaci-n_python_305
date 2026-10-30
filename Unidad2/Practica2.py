Dias_habiles=("Lunes","Miercoles","Viernes")
Dia=input("Ingresa el dia de tu visita:")
if Dia in Dias_habiles:
    print("Se registro tu visita!")
else:
    print("No hay atencion ese dia")