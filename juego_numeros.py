import random
count = 5


while(True):
    numero = random.randint(1, 30)
    numero_usuario = int(input('Elije un numero entre 1 al 30: '))
    if numero_usuario == numero:
        print('FELICIDADES HAS GANADO')
        print('El numero era: ', numero)
        print('Tu numero era: ', numero_usuario)
        break
    else:
        count = count - 1
        print('intenta de nuevo')
        print('The number was: ', numero)
        if count == 0:
            print('You are a LOSER')
            break