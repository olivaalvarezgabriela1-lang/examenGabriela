def leerDatos():
    dividendo = int(input("Escriba el dividendo: "))
    divisor = int(input("Escriba el divisor: "))
    return dividendo, divisor


def calcularDivision(dividendo, divisor):
    if divisor == 0:
        return "No se puede dividir por cero"
    elif dividendo % divisor == 0:
        return f"La división es exacta. Cociente: {dividendo // divisor}"
    else:
        return f"La división no es exacta. Cociente: {dividendo // divisor} Resto: {dividendo % divisor}"


def mostrarResultados(resultado):
    print(resultado)

def ejercicio_1():


 dividendo, divisor = leerDatos()
 resultado = calcularDivision(dividendo, divisor)
 mostrarResultados(resultado)