import variables
import funciones
import clases

#PREPARACIÓN DE LA PARTIDA
#Inicio del juego
print(variables.M_INICIO)
funciones.mostrar_instrucciones()

#Crear objetos de la clase tablero
jugador = clases.Tablero("jugador")
maquina = clases.Tablero("maquina")

#Colocar barcos de cada jugador
jugador.colocar_barcos()
maquina.colocar_barcos()

turno = 0 #turno 0 es para el jugador, turno 1 para la máquina

#INICIO DEL JUEGO
while True:
   
    if turno == 0:
        print(variables.M_TURNO, jugador.id_jugador)

        print(variables.M_TABLERO_JUGADOR)
        jugador.mostrar()
        print(variables.M_TABLERO_MAQUINA)
        maquina.mostrar(ocultar_barcos = True)

        fila, columna = funciones.pedir_coordenadas()
        resultado_disparo = maquina.recibir_disparo(fila, columna)
        print(variables.M_DISPARO, fila, columna)

        if resultado_disparo == variables.RESULTADO_TOCADO:
            print(variables.M_TOCADO)
            if not maquina.quedan_barcos():
                print(variables.M_VICTORIA)
                break
        elif resultado_disparo == variables.RESULTADO_AGUA:
            print(variables.M_AGUA)
            turno = 1
        elif resultado_disparo == variables.RESULTADO_INVALIDO:
            print(variables.M_ERROR)
        elif resultado_disparo == variables.RESULTADO_REPETIDO:
            print(variables.M_REPETIDO)

    else:
        print(variables.M_TURNO, maquina.id_jugador)

        fila, columna = funciones.disparo_maquina(jugador)
        resultado_disparo = jugador.recibir_disparo(fila,columna)
        print(variables.M_DISPARO, fila, columna)

        if resultado_disparo == variables.RESULTADO_TOCADO:
            print(variables.M_TOCADO)
            if not jugador.quedan_barcos():
                print(variables.M_DERROTA)
                break
        elif resultado_disparo == variables.RESULTADO_AGUA:
            print(variables.M_AGUA)
            turno = 0