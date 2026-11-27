import os
import time
import platform
from datetime import datetime
os.system('cls')
def operaciones_aritmeticas(valor1, valor2, operacion):
    if operacion == 1:
         return valor1 + valor2
    elif operacion == 2:
         return valor1 - valor2
    elif operacion == 3:
         return valor1 * valor2
    elif operacion == 4:
        if valor1 == 0 or valor2 == 0:
            return 'No se puede dividir por 0'
        else:
            return valor1 / valor2

while(True):
    
    print('Bienvenido al menu interactivo')
    print('1. Mostrar saludo')
    print('2. Mostrar informacion')
    print('3. Realizar una operacion')
    print('4. Salir del Menu')
    eleccion = int(input('Que te gustaria hacer?: '))
    
    if eleccion == 1:
        print('Hola, Espero que en estas fiestas navidenias te la pases muy bien')
        time.sleep(1)
       
    if eleccion == 2:
            print('Sistema: ', platform.system())
            print('Version: ', platform.version())
            print('Arquitectura', platform.architecture())
            print('Fecha y hora: ', datetime.now())  
            time.sleep(1)          
    if eleccion == 3:
         primero = int(input('Ingrese el 1er valor para su operacion: '))
         segundo = int(input('Ingrese el 2do valor para su operacion: '))
         operacion = int(input('Que operacion desea realizar hoy, elija\n 1. Suma\n 2. Resta\n 3. Multiplicacion\n 4. Division\n'))
         print(f'Has elegido {operacion}, el resultado es: {operaciones_aritmeticas(primero, segundo, operacion)}')
    
    if eleccion == 4:
        break
