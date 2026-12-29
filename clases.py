import numpy as np
import variables
#CLASE TABLERO
class Tablero:
    def __init__(self, id_jugador):
        self.tamano = variables.TAMANO_TABLERO
        self.barcos = variables.BARCOS.copy()
        self.id_jugador = id_jugador
        self.tablero = np.full((self.tamano, self.tamano), variables.AGUA)
        self.disparos = np.full((self.tamano, self.tamano), variables.AGUA)

    def colocar_barcos(self):
        for eslora in self.barcos.values():
            colocado = False

            while not colocado:
                fila = np.random.randint(0, self.tamano)
                columna = np.random.randint(0, self.tamano)
                orientacion = np.random.choice(variables.ORIENTACIONES)

                coordenadas = []
                for i in range(eslora):
                    if orientacion == "N":
                        coordenadas.append((fila-i, columna))
                    elif orientacion == "S":
                        coordenadas.append((fila+i, columna))
                    elif orientacion == "E":
                        coordenadas.append((fila, columna+i))
                    else:
                        coordenadas.append((fila, columna-i))

                posicion_valida = True
                for x,y in coordenadas:
                    if not 0 <= x < self.tamano:
                        posicion_valida = False
                        break
                    if not 0 <= y < self.tamano:
                        posicion_valida = False
                        break
                    if self.tablero[x,y] != variables.AGUA:
                        posicion_valida = False
                        break

                if posicion_valida:
                    for x, y in coordenadas:
                        self.tablero[x,y] = variables.BARCO
                    colocado = True

    def quedan_barcos(self):
        comparacion = self.tablero == variables.BARCO
        if comparacion.any():
            return True
        else:
            return False

    def recibir_disparo(self, fila, columna):
        if not (0 <= fila < self.tamano and 0 <= columna < self.tamano):
            return variables.RESULTADO_INVALIDO
        if self.disparos[fila, columna] == variables.AGUA_DISPARADA or self.disparos[fila, columna] == variables.TOCADO:
            return variables.RESULTADO_REPETIDO
        if self.tablero[fila, columna] == variables.BARCO:
            self.tablero[fila, columna] = variables.TOCADO
            self.disparos[fila, columna] = variables.TOCADO
            return variables.RESULTADO_TOCADO
        elif self.tablero[fila, columna] == variables.AGUA:
            self.tablero[fila, columna] = variables.AGUA_DISPARADA
            self.disparos[fila, columna] = variables.AGUA_DISPARADA
            return variables.RESULTADO_AGUA

    def mostrar(self, ocultar_barcos = False):
        if ocultar_barcos:
            print(self.disparos)
        else:
            print(self.tablero)