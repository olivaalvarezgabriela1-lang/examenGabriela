def leerDatos():
  print('ECUACIÓN A X + B = 0')
  a = float(input('Escriba el valor del coeficiente a: '))
  b = float(input('Escriba el valor del coeficiente b: '))
  return a,b

def calcularDivision(a,b):
  if a == 0 and b == 0:
   return'Todos los números son solución'
  else:
   if a == 0:
     return'La ecuación no tiene solución'
   else:
     x = -b / a
     return f'La ecuación tiene una solución: {x}'
def mostrarResultados(resultado):
    print(resultado)


def ejercicio_2():
 a,b = leerDatos()
 resultado = calcularDivision(a,b)
 mostrarResultados(resultado)