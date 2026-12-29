# hundir-la-flota
Team Challenge 1

# Hundir la flota - descripción y reglas del juego

Juego desarrollado en Python para el Sprint 3
de The Bridge, en el que un jugador se enfrenta a la máquina.

Reglas del juego:
1. El jugador comienza la partida
2. Las coordenadas se introducen como dos números separados por un espacio
3. Si el disparo acierta, se mantiene el turno del jugador que ha acertado
4. Si el disparo falla (agua), se pasa el turno al contrincante
5. Los disparos repetidos y las coordenadas inválidas no consumen el turno
6. Gana quien consigue destruir toda la flota rival

## Instalación

    pip install -r requirements.txt

## Ejecución

    python main.py

## Símbolos del tablero

| Símbolo | Significado |
| - | Casilla sin disparar |
| B | Barco sin tocar |
| O | Disparo en agua |
| X | Barco tocado |