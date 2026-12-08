"""EJERCICIO 04 CM A METROS ---Vane---"""
def cm_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print(f"Aviso: '{texto}' no es un número válido")
    else:
        metros = cm / 100
        print(metros)

cm_a_metros("250")
cm_a_metros("dos")