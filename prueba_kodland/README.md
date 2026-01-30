
# Juego de Carreras en Pygame

Este proyecto es un **videojuego de carreras en 2D** desarrollado en **Python** utilizando la librería **Pygame**.  
El jugador controla un auto que debe esquivar enemigos dentro de una pista, acumulando puntaje mientras la dificultad aumenta progresivamente.

---

## Objetivo del juego

El objetivo principal es **sobrevivir el mayor tiempo posible**, evitando colisiones con los autos enemigos y manteniendo las vidas del jugador mientras el puntaje aumenta.

---

## Controles del juego


**A** Mover el auto a la izquierda
**D** Mover el auto a la derecha
**W** Mover el auto hacia arriba
**S** Mover el auto hacia abajo
**ESC** Pausar el juego
**ENTER** Iniciar / continuar
**M** Volver al menú principal (en pausa)

---

## Funcionalidades principales

- **Menú principal** para iniciar o salir del juego
- **Menú de pausa** accesible con la tecla ESC
- **Sistema de vidas** (el jugador inicia con 3 vidas)
- **Sistema de puntaje** que aumenta con el tiempo
- **Dificultad progresiva** incrementando la velocidad y frecuencia de los enemigos
- **Deteccion de colisiones** entre el auto del jugador y los enemigos
- **Pantalla de Game Over** al perder todas las vidas

---

## Funcionamiento del juego

- El jugador controla un auto que se mueve dentro de una pista delimitada.
- Los enemigos aparecen de forma aleatoria desde la parte superior de la pantalla.
- Cada colisión con un enemigo reduce una vida.
- El puntaje aumenta continuamente mientras el jugador sigue vivo.
- Cada cierto puntaje alcanzado:
  - Aumenta la velocidad de los enemigos.
  - Aparecen con mayor frecuencia.
- El juego termina cuando las vidas llegan a cero.


