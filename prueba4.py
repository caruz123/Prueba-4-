


def menu():
    print(""" MENU PRINCIPAL 
            1. Agregar libro
            2. Buscar libro
            3. Eliminar libro
            4. Actualizar destacados
            5. Mostrar libros 
            6. Salir""")
def Elegir_opcion():
    opcion=0
    while opcion< 1 or opcion >6:
        try:
            opcion>1 or opcion>6
            print('opcion no valida')
        except ValueError:
            print('ingrese un numero entero')
    return opcion 
def agregar_libro():
    libro=input('ingrese el titulo del libro: ').strip
    if libro!='':
        print(' ')

def buscar_libro():

def Eliminar_libro():

def Actualizar_destacados():

def Mostrar_libros():

def salir():

