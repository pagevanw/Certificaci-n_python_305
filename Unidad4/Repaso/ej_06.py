"""EJERCICIO 06 LIMITES EDAD ---Vane---"""
from edades import validar_edad

for valor in (0, 120, 121):
    try:
        devuelto = validar_edad(valor)
        print(f"Entrada {valor}: devuelto -> {devuelto}")
    except ValueError as error:
        print(f"Entrada {valor}: excepción ValueError -> {error}")