import pygame
import colorsys
import math

from physics import MAX_SPEED


WHITE  = (255, 255, 255)
GREEN  = (0,   255,   0)
YELLOW = (255, 255,   0)
BLACK  = (0,     0,   0)
GRAY   = (40,   40,  40)

# Cuántos frames guarda la estela de cada boid
TRAIL_LENGTH = 6


def speed_color(vx, vy, alpha=255):
    """
    Devuelve un color según la velocidad:
      azul (lento) → verde → rojo/amarillo (rápido).
    """
    speed = (vx * vx + vy * vy) ** 0.5
    t = min(speed / MAX_SPEED, 1.0)
    hue = (1.0 - t) * 0.66
    r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 1.0)
    return (int(r * 255), int(g * 255), int(b * 255))


def draw_boid_arrow(screen, boid, color):
    """
    Dibuja cada boid como una pequeña flecha que apunta
    en la dirección de su velocidad.
    """
    speed = (boid.vx ** 2 + boid.vy ** 2) ** 0.5
    if speed == 0:
        return

    # Normalizar dirección
    nx = boid.vx / speed
    ny = boid.vy / speed

    # Punta de la flecha
    tip_x = boid.x + nx * 7
    tip_y = boid.y + ny * 7

    # Base de la flecha (perpendicular)
    perp_x = -ny * 3
    perp_y =  nx * 3

    base_x = boid.x - nx * 4
    base_y = boid.y - ny * 4

    points = [
        (tip_x,              tip_y),
        (base_x + perp_x,   base_y + perp_y),
        (base_x - perp_x,   base_y - perp_y),
    ]

    pygame.draw.polygon(screen, color, points)


def draw_boids(screen, boids, history):
    """
    Dibuja todos los boids con su flecha de dirección y una pequeña estela.
    history: lista (deque) de frames anteriores para la estela.
    """
    # Dibujar estela (frames anteriores, cada vez más pequeña y oscura)
    for age, old_boids in enumerate(history):
        fade = (age + 1) / (TRAIL_LENGTH + 1)
        for boid in old_boids:
            r, g, b = speed_color(boid.vx, boid.vy)
            trail_color = (int(r * fade * 0.5), int(g * fade * 0.5), int(b * fade * 0.5))
            radius = max(1, int(2 * fade))
            pygame.draw.circle(screen, trail_color, (int(boid.x), int(boid.y)), radius)

    # Dibujar boids actuales como flechas
    for boid in boids:
        color = speed_color(boid.vx, boid.vy)
        draw_boid_arrow(screen, boid, color)


def draw_legend(screen, font):
    """
    Dibuja una leyenda en la esquina inferior derecha
    explicando el significado del color.
    """
    w = screen.get_width()
    h = screen.get_height()

    label = font.render("Velocidad:", True, WHITE)
    screen.blit(label, (w - 160, h - 40))

    # Degradado de azul a rojo
    for i in range(100):
        t = i / 99
        hue = (1.0 - t) * 0.66
        r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 1.0)
        pygame.draw.line(
            screen,
            (int(r * 255), int(g * 255), int(b * 255)),
            (w - 160 + i, h - 20),
            (w - 160 + i, h - 10)
        )

    slow = font.render("Lento", True, WHITE)
    fast = font.render("Rápido", True, WHITE)
    screen.blit(slow, (w - 165, h - 18))
    screen.blit(fast, (w -  65, h - 18))


def draw_info(screen, font, fps, entities, mode, workers, cpu_cores):
    """Panel de información en la esquina superior izquierda."""
    info = [
        f"FPS: {fps:.1f}",
        f"Entidades: {entities}",
        f"Modo: {mode}",
        f"Workers: {workers}",
        f"CPU Cores: {cpu_cores}",
        "",
        "SPACE = Cambiar modo",
        "1 / 2 / 3 = Cantidad",
        "ESC = Salir",
    ]
    for i, text in enumerate(info):
        surface = font.render(text, True, GREEN)
        screen.blit(surface, (10, 10 + i * 22))


def draw_title(screen, font):
    """Título en la parte superior central."""
    title = font.render(
        "SIMULADOR DE ENJAMBRE  –  Programación Funcional + Multiprocessing",
        True, YELLOW
    )
    x = screen.get_width() // 2 - title.get_width() // 2
    screen.blit(title, (x, 10))


def render(screen, state, fps, mode, workers, cpu_cores, history):
    """
    Función principal de renderizado. Limpia la pantalla y
    dibuja todos los elementos del frame actual.
    """
    screen.fill(BLACK)

    draw_boids(screen, state.boids, history)

    font_small = pygame.font.SysFont("Arial", 16)
    font_title = pygame.font.SysFont("Arial", 18, bold=True)

    draw_info(screen, font_small, fps, len(state.boids), mode, workers, cpu_cores)
    draw_title(screen, font_title)
    draw_legend(screen, font_small)

    pygame.display.flip()
