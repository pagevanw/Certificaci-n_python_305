"""EJERCICIO 03 REPARTIR ---Vane---"""
def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Error de formato ({error})")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero")
    return None

for divisor in ("5", "0", "5.5"):
    resultado = repartir(20, divisor)
    print(f"repartir(20, {divisor!r}) -> {resultado}")