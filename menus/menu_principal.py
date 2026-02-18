from Resueltos.ejercicio1 import ejercicio_1
from Resueltos.ejercicio2 import ejercicio_2
from Ejercios.ejercicio3 import ejerciocio_3

def menuPrincipal():
    while True:
        print("menu")
        print("1. Ejercicio1")
        print("2. Ejercicio2")
        print("3. Ejercicio3")
        print("4. Saler")
        
        op=int(input("Elija la opción deseada: "))
        match(op):
            case 1:
                ejercicio_1()
            case 2:
                ejercicio_2()
            case 3:
                ejerciocio_3()
            case 4:
                print("Hata pronto")
                break
            
            
                
        