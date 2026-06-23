from typing import NamedTuple, Tuple


class Boid(NamedTuple):
    """
    Representa una entidad del enjambre (un 'boid').

    Los boids son los agentes individuales de la simulación.
    Cada uno tiene una posición (x, y) y una velocidad (vx, vy).

    Se usa NamedTuple para garantizar inmutabilidad: en programación
    funcional no se modifica el estado, sino que se crean nuevas
    instancias en cada paso de la simulación.

    Atributos:
        x  (float): Posición horizontal en píxeles.
        y  (float): Posición vertical en píxeles.
        vx (float): Componente horizontal de la velocidad.
        vy (float): Componente vertical de la velocidad.
    """
    x: float
    y: float
    vx: float
    vy: float

    def speed(self) -> float:
        """Retorna la rapidez escalar del boid (módulo del vector velocidad)."""
        return (self.vx ** 2 + self.vy ** 2) ** 0.5

    def move(self, width: int, height: int) -> "Boid":
        """
        Retorna un nuevo Boid con la posición actualizada según su velocidad,
        aplicando wrap-around en los bordes de la pantalla.
        """
        x = (self.x + self.vx) % width
        y = (self.y + self.vy) % height
        return Boid(x=x, y=y, vx=self.vx, vy=self.vy)


class GameState(NamedTuple):
    """
    Estado completo de la simulación en un instante de tiempo.

    También inmutable: cada frame de la simulación produce un nuevo
    GameState en vez de modificar el existente. Esto facilita el
    razonamiento sobre el programa y permite paralelizar la actualización.

    Atributos:
        boids (Tuple[Boid, ...]): Tupla con todos los boids activos.
    """
    boids: Tuple[Boid, ...]

    def count(self) -> int:
        """Retorna la cantidad de boids en la simulación."""
        return len(self.boids)
