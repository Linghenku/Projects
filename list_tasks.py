lista = []

def add_list(nuevo):
    lista.append(nuevo)
    #return lista

def show_list():
    print(lista)
    
def removing_list(eliminacion):
    lista.remove(eliminacion)
    
    
while(True):
    print('MENU PRINCIPAL')
    print('1. AGREGAR LA LISTA')
    print('2. MOSTRAR TAREAS GUARDADAS')
    print('3. ELIMINAR UNA TAREA')
    print('4. SALIR DEL PROGRAMA')
    eleccion = int(input('QUE DESEA HACER: '))

    if eleccion == 1:
        nuevo = input('Agregue su tarea1: ')
        add_list(nuevo)
    
    if eleccion == 2:
        show_list()
        
    if eleccion == 3:
        eliminacion = input('QUE DESEA ELIMINAR: ')
        removing_list(eliminacion)
         
    if eleccion == 4:
        break