import os
import time

#password = 'k0LP3tbOu8'
password2 = ''
count = 3
bandera = False

def validator_password(password):
        if password == "123abc":
            return 'Acceso'
        else:
            return 'Intenta de nuevo'
       
def create_password(password2):
  return 'CREADA'
  
print('Elije una de las siguientes opciones')
print('1. Iniciar Sesion\n2. Crear Contraseña\n3. Salir')
eleccion = int(input())

while not bandera:
    if eleccion == 1:
        password = input('Ingresa tu contraseña: ')
        print(validator_password(password))
        if validator_password(password) == 'Acceso':
            bandera = True
     
    if eleccion == 2:
        password2 = input('Ingresa tu nueva contraseña: ')
        if len(password2) < 8:
            print('La contrasenia debe tener al menos 8 caracteres')
        else:
            if validator_password(password2):
                bandera = True
                print(create_password(password2))
    

