import numpy as np
import variables

# funcion mostrar_instrucciones()
def mostrar_instrucciones():
    print(variables.M_INSTRUCCIONES)

# funcion validar_coordenadas(entrada)
def validar_coordenadas(entrada):
    #leer la entrada comprobando que solo se han metido dos coordenadas y que son numeros entre 0 y 9
    coordenadas = entrada.split()

    if len(coordenadas) != 2:
        return None
    
    try: 
        x = int(coordenadas[0])
        y = int(coordenadas[1])
    except ValueError:
        return None

    if not 0 <= x < variables.TAMANO_TABLERO:
        return None
    if not 0 <= y < variables.TAMANO_TABLERO:
        return None
    return (x,y)

#funcion pedir_coordenadas()
def pedir_coordenadas():
    while True: #se repite hasta salir de la funcion porque las coordenadas son validas
        entrada = input(variables.M_INPUT)
        coordenadas = validar_coordenadas(entrada)
        if coordenadas is not None:
            return coordenadas
        else:
            print(variables.M_ERROR)

#funcion disparo_maquina(tablero_rival)
def disparo_maquina(tablero_rival):
    while True:
        x = np.random.randint(0, variables.TAMANO_TABLERO)
        y = np.random.randint(0, variables.TAMANO_TABLERO)

        casilla = tablero_rival.disparos[x,y]

        if casilla != variables.TOCADO and casilla != variables.AGUA_DISPARADA:
            return x,y