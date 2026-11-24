import os
import time
os.system('cls')
text = ''
shift = ''
#aqui se hara la encriptacion
def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
       shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
   return caesar(text, shift, encrypt=False)    

#se simlua que carga el sistema
print('Cargando', end='')
for i in range(8):
    time.sleep(0.5)
    print('.', end='', flush=True)

print()
time.sleep(2)
os.system('cls')
while(True):
    try:
        print('=' * 80)
        print('***********       BIENVENIDOS AL SISTEMA DE ENCRIPTACION CESAR       ***********')
        print('=' * 80)
        time.sleep(2)
        eleccion = int(input('\nPara encriptar elija opcion 1: \nPara Desencriptar elija opcion 2: \nPara salir elija opcion 3: \n'))

        if eleccion < 1 or eleccion > 3:
            print('Debes elejir una opcion valida, intenta de nuevo')
            time.sleep(2)
            os.system('cls')
    
        if eleccion == 1:
            text = str(input('Escriba el texto a encriptar: '))
            shift = int(input('A que numero sera de desplazamiento: '))
            print(encrypt(text, shift))
            break
    
        if eleccion == 2:
            text = str(input('Escriba el texto a desencriptar: '))
            shift = int(input('A que numero sera de desplazamiento: '))
            print(decrypt(text, shift))
            break
        if eleccion == 3:
            break
    
    except ValueError:
        print('Solo deben ser digitos numericos, intenta de nuevo')
        time.sleep(2)
        os.system('cls')
        

input('Presiona un tecla para cerrar el programa')


