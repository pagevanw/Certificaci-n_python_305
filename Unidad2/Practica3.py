def crear_perfil(numero_control,**datos):
    return{"numero de control":numero_control,**datos}
perfil=crear_perfil("560195",nombre="manu",semestre="tercero",carrera="programacion")
print(perfil["numero de control"], perfil["nombre"], perfil['semestre'], perfil["carrera"])
def crear_perfil(numero_control,**datos):
    return{"numero de control":numero_control,**datos}
perfil=crear_perfil("847397",nombre="monse",semestre="tercero",carrera="programacion")
print(perfil["numero de control"], perfil["nombre"], perfil['semestre'], perfil["carrera"])