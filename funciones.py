import numpy as np
import variables

def mostrar_instrucciones():
    """
    Muestra las instrucciones del juego
    """
    print(variables.M_INSTRUCCIONES)

def validar_coordenadas(entrada):
    """
    Comprueba el formato y rango de las coordenadas

    Args:
        entrada (str): Coordenadas introducidas por el jugador, separadas por un espacio

    Returns:
        tuple or None: Fila y columna si son válidas, o None si la entrada es incorrecta
    """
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


def pedir_coordenadas():
    """
    Solicita coordenadas al jugador hasta obtener una entrada válida

    Returns: 
        tuple: Fila y columna del disparo
    """
    while True: #se repite hasta salir de la funcion porque las coordenadas son validas
        entrada = input(variables.M_INPUT)
        coordenadas = validar_coordenadas(entrada)
        if coordenadas is not None:
            return coordenadas
        else:
            print(variables.M_ERROR)


def disparo_maquina(tablero_rival):
    """
    Genera coordenadas aleatorias sin repetir disparos

    Args:
        tablero_rival(Tablero): Tablero del jugador que recibirá el disparo

    Returns:
        tuple: Fila y columna del disparo
    """
    while True:
        x = np.random.randint(0, variables.TAMANO_TABLERO)
        y = np.random.randint(0, variables.TAMANO_TABLERO)

        casilla = tablero_rival.disparos[x,y]

        if casilla != variables.TOCADO and casilla != variables.AGUA_DISPARADA:
            return x,y