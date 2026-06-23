# Simulador de Enjambre – Boids

Simulación del comportamiento de enjambres basada en el algoritmo de
**Craig Reynolds (1986)**, combinando **programación funcional** y
**procesamiento paralelo** con Python.

## Requisitos

```
Python 3.10+
pygame
```

Instalar dependencias:

```bash
pip install pygame
```

## Cómo ejecutar

```bash
python main.py
```

## Controles

| Tecla        | Acción                              |
|--------------|-------------------------------------|
| `SPACE`      | Cambiar entre modo PARALELO / SECUENCIAL |
| `1`          | 500 boids                          |
| `2`          | 1000 boids                         |
| `3`          | 2000 boids                         |
| `+` / `-`    | Aumentar / reducir workers         |
| `ESC`        | Salir                              |

## Estructura del proyecto

| Archivo        | Descripción                                      |
|----------------|--------------------------------------------------|
| `model.py`     | Clases de datos inmutables: `Boid` y `GameState` |
| `physics.py`   | Reglas del enjambre: alineación, cohesión, separación |
| `parallel.py`  | Actualización paralela con `multiprocessing.Pool` |
| `render.py`    | Visualización con pygame: flechas, estela, leyenda |
| `main.py`      | Bucle principal y manejo de eventos              |
| `benchmark.py` | Comparativa de rendimiento secuencial vs paralelo |

## Reglas del enjambre

- **Alineación**: cada boid imita la dirección promedio de sus vecinos.
- **Cohesión**: cada boid se dirige hacia el centro del grupo cercano.
- **Separación**: los boids se repelen al estar demasiado juntos.

## Visualización

Los boids se representan como flechas cuyo **color indica la velocidad**:

- 🔵 Azul → lento
- 🟢 Verde → velocidad media
- 🔴 Rojo/amarillo → rápido

Una pequeña **estela** muestra las últimas posiciones de cada boid.

## Rendimiento

El modo **PARALELO** distribuye el cálculo entre los núcleos de CPU
disponibles usando `multiprocessing.Pool`. Para ver el impacto ejecuta:

```bash
python benchmark.py
```
