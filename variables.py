#Constantes
TAMANO_TABLERO = 10

BARCOS = {
    "barco_1": 1,
    "barco_2": 1,
    "barco_3": 1,
    "barco_4": 1,
    "barco_5": 2,
    "barco_6": 2,
    "barco_7": 2,
    "barco_8": 3,
    "barco_9": 3,
    "barco_10": 4,
}

TOTAL_CASILLAS_BARCO = sum(BARCOS.values())

#Símbolos del tablero
AGUA = "-" #agua sin disparar
BARCO = "B" #barco sin disparar
AGUA_DISPARADA = "O" #agua disparada
TOCADO = "X" #barco disparado

#Orientaciones
ORIENTACIONES = ["N","S","E","O"]

#Posibles resultados ante un disparo
RESULTADO_TOCADO = "tocado"
RESULTADO_AGUA = "agua"
RESULTADO_REPETIDO = "repetido"
RESULTADO_INVALIDO = "invalido"

#Mensajes fijos
M_INICIO = "Bienvenido a HUNDIR LA FLOTA"
M_INSTRUCCIONES = """
- Introduce las coordenadas del disparo separadas por un espacio
- Si aciertas, vuelves a disparar
- Si fallas, el turno pasa a tu rival
- Gana quien consiga destruir toda la flota enemiga
"""
M_TABLERO_JUGADOR = "----- TABLERO JUGADOR -----"
M_TABLERO_MAQUINA = "----- TABLERO MAQUINA -----"
M_TURNO = "Turno de: "
M_TOCADO = "Tocado!"
M_AGUA = "Agua"
M_DISPARO = "Has disparado a: "
M_REPETIDO = "Ya has disparado a esa casilla"
M_ERROR = "Coordenadas no válidas, vuelve a intentarlo"
M_VICTORIA = "Enhorabuena! Has ganado"
M_DERROTA = "La máquina ha hundido tu flota"
M_INPUT = "Introduce las coordenadas de disparo (dos numeros separados por un espacio): "