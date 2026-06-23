from model import Boid

# ---------------------------------------------------------------------------
# Parámetros del comportamiento del enjambre
# ---------------------------------------------------------------------------

# Radio dentro del cual un boid "ve" a sus vecinos
VISION_RADIUS = 60

# Distancia mínima antes de activar la separación
SEPARATION_DISTANCE = 18

# Velocidad y fuerza máximas permitidas
MAX_SPEED = 4
MAX_FORCE = 0.1

# Pesos de cada regla (ajustar para cambiar el comportamiento visual)
ALIGNMENT_WEIGHT  = 1.0   # Imitar dirección del grupo
COHESION_WEIGHT   = 0.6   # Atraerse hacia el centro del grupo
SEPARATION_WEIGHT = 2.0   # Repelerse para no chocar


# ---------------------------------------------------------------------------
# Utilidades vectoriales
# ---------------------------------------------------------------------------

def limit_vector(vx, vy, max_value):
    """Limita la magnitud de un vector sin cambiar su dirección."""
    magnitude = (vx * vx + vy * vy) ** 0.5
    if magnitude > max_value and magnitude > 0:
        factor = max_value / magnitude
        return vx * factor, vy * factor
    return vx, vy


def distance(b1, b2):
    """Distancia euclidiana entre dos boids."""
    return ((b1.x - b2.x) ** 2 + (b1.y - b2.y) ** 2) ** 0.5


# ---------------------------------------------------------------------------
# Las tres reglas de Craig Reynolds (1986)
# ---------------------------------------------------------------------------

def alignment(boid, neighbors):
    """
    Regla 1 – Alineación: el boid intenta moverse en la misma
    dirección que el promedio de sus vecinos.
    """
    if not neighbors:
        return 0, 0

    avg_vx = sum(n.vx for n in neighbors) / len(neighbors)
    avg_vy = sum(n.vy for n in neighbors) / len(neighbors)

    steer_x = avg_vx - boid.vx
    steer_y = avg_vy - boid.vy

    return limit_vector(steer_x, steer_y, MAX_FORCE)


def cohesion(boid, neighbors):
    """
    Regla 2 – Cohesión: el boid se dirige hacia el centro de masa
    de sus vecinos para mantener el grupo unido.
    """
    if not neighbors:
        return 0, 0

    center_x = sum(n.x for n in neighbors) / len(neighbors)
    center_y = sum(n.y for n in neighbors) / len(neighbors)

    desired_x = center_x - boid.x
    desired_y = center_y - boid.y

    return limit_vector(desired_x, desired_y, MAX_FORCE)


def separation(boid, neighbors):
    """
    Regla 3 – Separación: el boid se aleja de vecinos demasiado cercanos
    para evitar colisiones. La fuerza es inversamente proporcional a la distancia.
    """
    steer_x = 0
    steer_y = 0
    count = 0

    for other in neighbors:
        d = distance(boid, other)
        if 0 < d < SEPARATION_DISTANCE:
            # Más fuerza cuanto más cercano
            steer_x += (boid.x - other.x) / d
            steer_y += (boid.y - other.y) / d
            count += 1

    if count == 0:
        return 0, 0

    steer_x /= count
    steer_y /= count

    return limit_vector(steer_x, steer_y, MAX_FORCE)


# ---------------------------------------------------------------------------
# Actualización de un boid
# ---------------------------------------------------------------------------

def get_neighbors(boid, all_boids):
    """Retorna la lista de boids dentro del radio de visión."""
    return [
        other
        for other in all_boids
        if other is not boid and distance(boid, other) < VISION_RADIUS
    ]


def update_boid(boid, all_boids, width, height):
    """
    Calcula el nuevo estado de un boid aplicando las tres reglas
    y retorna una nueva instancia de Boid (sin mutar la original).
    """
    neighbors = get_neighbors(boid, all_boids)

    ax1, ay1 = alignment(boid, neighbors)
    ax2, ay2 = cohesion(boid, neighbors)
    ax3, ay3 = separation(boid, neighbors)

    vx = (
        boid.vx
        + ax1 * ALIGNMENT_WEIGHT
        + ax2 * COHESION_WEIGHT
        + ax3 * SEPARATION_WEIGHT
    )

    vy = (
        boid.vy
        + ay1 * ALIGNMENT_WEIGHT
        + ay2 * COHESION_WEIGHT
        + ay3 * SEPARATION_WEIGHT
    )

    vx, vy = limit_vector(vx, vy, MAX_SPEED)

    # Wrap-around: al salir por un borde reaparece por el opuesto
    x = (boid.x + vx) % width
    y = (boid.y + vy) % height

    return Boid(x=x, y=y, vx=vx, vy=vy)
