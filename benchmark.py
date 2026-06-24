import time
import random
import multiprocessing

from model import Boid
from parallel import (
    parallel_update,
    sequential_update
)


WIDTH = 1000
HEIGHT = 700



# -----------------------------------
# Generar entidades de prueba
# -----------------------------------

def create_boids(amount):

    return tuple(

        Boid(

            x=random.randint(0, WIDTH),

            y=random.randint(0, HEIGHT),

            vx=random.uniform(-2,2),

            vy=random.uniform(-2,2)

        )

        for _ in range(amount)

    )



# -----------------------------------
# Medición secuencial
# -----------------------------------

def test_sequential(boids):


    start = time.perf_counter()


    sequential_update(

        boids,

        WIDTH,

        HEIGHT

    )


    end = time.perf_counter()


    return end - start




# -----------------------------------
# Medición paralela
# -----------------------------------

def test_parallel(
    boids,
    workers
):


    start = time.perf_counter()


    parallel_update(

        boids,

        WIDTH,

        HEIGHT,

        workers

    )


    end = time.perf_counter()


    return end - start




# -----------------------------------
# Benchmark principal
# -----------------------------------

def main():


    workers = multiprocessing.cpu_count()


    print("==============================")

    print(" BENCHMARK ENJAMBRE ")

    print("==============================")

    print(
        f"CPU detectados: {workers}"
    )


    amounts = [

        1000,

        3000,

        5000

    ]


    print()


    for amount in amounts:


        print(
            f"\nEntidades: {amount}"
        )


        boids = create_boids(amount)



        seq_time = test_sequential(

            boids

        )



        par_time = test_parallel(

            boids,

            workers

        )



        print(

            f"Secuencial: {seq_time:.6f} segundos"

        )


        print(

            f"Paralelo:   {par_time:.6f} segundos"

        )



        mejora = (

            seq_time / par_time

        )


        print(

            f"Mejora: {mejora:.2f}x"

        )




if __name__ == "__main__":

    main()