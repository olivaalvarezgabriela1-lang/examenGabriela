def leerDatos():
    cm = int(input("Ingrese una distancia en centímetros: "))
    return cm


def calcularDivision(cm):
    if cm <= 0:
        return None
    else:
        km = cm // 100000
        resto = cm % 100000
        m = resto // 100
        cm_restantes = resto % 100
        return km, m, cm_restantes


def mostrarResultados(resultado):
    if resultado is None:
        print("Debe escribir una distancia mayor que cero.")
    else:
        km, m, cm_restantes = resultado
        print("La distancia equivale a:")
        print(f"{km} kilómetros")
        print(f"{m} metros")
        print(f"{cm_restantes} centímetros")

def ejerciocio_3():
 cm = leerDatos()
 resultado = calcularDivision(cm)
 mostrarResultados(resultado)