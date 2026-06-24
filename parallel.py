from multiprocessing import Pool, cpu_count

from physics import update_boid


def split_chunks(data, workers):
    """
    Divide una lista o tupla en partes similares.
    """

    chunk_size = max(1, len(data) // workers)

    return [
        data[i:i + chunk_size]
        for i in range(0, len(data), chunk_size)
    ]


def update_chunk(args):
    """
    Worker ejecutado por cada proceso.
    """

    chunk, all_boids, width, height = args

    return tuple(
        update_boid(
            boid,
            all_boids,
            width,
            height
        )
        for boid in chunk
    )


def parallel_update(
    boids,
    width,
    height,
    workers=None
):
    """
    Actualización paralela.
    """

    if workers is None:
        workers = cpu_count()

    chunks = split_chunks(
        boids,
        workers
    )

    work = [
        (
            chunk,
            boids,
            width,
            height
        )
        for chunk in chunks
    ]

    with Pool(processes=workers) as pool:

        results = pool.map(
            update_chunk,
            work
        )

    return tuple(
        boid
        for group in results
        for boid in group
    )


def sequential_update(
    boids,
    width,
    height
):
    """
    Actualización secuencial.
    """

    return tuple(
        update_boid(
            boid,
            boids,
            width,
            height
        )
        for boid in boids
    )