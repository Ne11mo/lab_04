import random


def random_array(size: int, seed: int | None = None) -> list[int]:
    if size < 0:
        raise ValueError("Размер должен быть неотрицательным")

    rng = random.Random(seed)
    return [rng.randint(-10000, 10000) for _ in range(size)]


def sorted_array(size: int, seed: int | None = None) -> list[int]:
    return sorted(random_array(size, seed=seed))


def reversed_array(size: int, seed: int | None = None) -> list[int]:
    return sorted(random_array(size, seed=seed), reverse=True)


def nearly_sorted_array(size: int, seed: int | None = None) -> list[int]:
    result = sorted_array(size, seed=seed)
    if size < 2:
        return result

    rng = random.Random(seed)
    i = rng.randrange(size - 1)
    result[i], result[i + 1] = result[i + 1], result[i]
    return result


def duplicates_array(size: int, seed: int | None = None) -> list[int]:
    if size < 0:
        raise ValueError("Размер должен быть неотрицательным")

    rng = random.Random(seed)
    return [rng.randint(5, 10) for _ in range(size)]
