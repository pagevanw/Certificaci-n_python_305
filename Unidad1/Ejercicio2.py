try:
    alumnos=["Vanessa","Emamnuel","Monse","Julio Saul","Paola","Rosalia","Francisco","Adriana","Max","Juan Carlos"]
    calificaciones=[9.5,7.0,9.9,8.7,9.7,9.4,7.8,10.0,6.8,7.2]
    print(alumnos[0], calificaciones[0])
    print(alumnos[1], calificaciones[1])
    print(alumnos[2], calificaciones[2])
    print(alumnos[3], calificaciones[3])
    print(alumnos[4], calificaciones[4])
    print(alumnos[5], calificaciones[5])
    print(alumnos[6], calificaciones[6])
    print(alumnos[7], calificaciones[7])
    print(alumnos[8], calificaciones[8])
    print(alumnos[9], calificaciones[9])
except IndexError:
    print("Indice incorrecto")
