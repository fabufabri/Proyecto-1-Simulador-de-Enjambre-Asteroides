"""
Simulador de Enjambre (Boids)
==============================
Implementación basada en las reglas de Craig Reynolds (1986):
  - Alineación:  imitar la dirección del grupo
  - Cohesión:    acercarse al centro del grupo
  - Separación:  evitar colisiones entre boids

Características técnicas:
  - Programación funcional: estado inmutable (NamedTuple)
  - Paralelismo: multiprocessing.Pool para actualización concurrente
  - Visualización: pygame con color por velocidad, flechas y estela
"""

import pygame
import random
import multiprocessing
from collections import deque
from time import perf_counter

from model import Boid, GameState
from parallel import parallel_update, sequential_update
from render import render, TRAIL_LENGTH


WIDTH  = 1000
HEIGHT = 700

AMOUNTS = {
    pygame.K_1: 500,
    pygame.K_2: 1000,
    pygame.K_3: 2000,
}


# ---------------------------------------------------------------------------
# Estado inicial
# ---------------------------------------------------------------------------

def create_boids(amount):
    """Crea un enjambre inicial con posiciones y velocidades aleatorias."""
    return tuple(
        Boid(
            x  = random.uniform(0, WIDTH),
            y  = random.uniform(0, HEIGHT),
            vx = random.uniform(-2, 2),
            vy = random.uniform(-2, 2),
        )
        for _ in range(amount)
    )


# ---------------------------------------------------------------------------
# Actualización funcional
# ---------------------------------------------------------------------------

def update(state, mode, workers):
    """
    Produce un nuevo GameState aplicando las reglas del enjambre.
    No modifica el estado recibido (estilo funcional puro).
    """
    if mode == "PARALELO":
        nuevos = parallel_update(state.boids, WIDTH, HEIGHT, workers)
    else:
        nuevos = sequential_update(state.boids, WIDTH, HEIGHT)

    return GameState(boids=nuevos)


# ---------------------------------------------------------------------------
# Bucle principal
# ---------------------------------------------------------------------------

def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Simulador de Enjambre")

    clock   = pygame.time.Clock()
    cores   = multiprocessing.cpu_count()
    workers = cores
    mode    = "PARALELO"
    amount  = 1000

    state   = GameState(boids=create_boids(amount))
    history = deque(maxlen=TRAIL_LENGTH)   # estela de frames anteriores

    running = True

    while running:

        # ---- Eventos -------------------------------------------------------
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                # Cambiar modo secuencial / paralelo
                if event.key == pygame.K_SPACE:
                    mode = "SECUENCIAL" if mode == "PARALELO" else "PARALELO"

                # Cambiar cantidad de boids
                if event.key in AMOUNTS:
                    amount = AMOUNTS[event.key]
                    state  = GameState(boids=create_boids(amount))
                    history.clear()

                # Aumentar / reducir workers con + y -
                if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                    workers = min(workers + 1, cores * 2)

                if event.key == pygame.K_MINUS:
                    workers = max(1, workers - 1)

                if event.key == pygame.K_ESCAPE:
                    running = False

        # ---- Actualización -------------------------------------------------
        history.appendleft(state.boids)   # guardar frame para la estela
        state = update(state, mode, workers)

        # ---- Render --------------------------------------------------------
        fps = clock.get_fps()
        render(screen, state, fps, mode, workers, cores, history)

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
