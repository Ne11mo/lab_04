import csv
from statistics import mean, median
from time import perf_counter

from .generators import (
    duplicates_array,
    nearly_sorted_array,
    random_array,
    reversed_array,
    sorted_array,
)
from .sorts import bubble_sort, merge_sort

GENERATORS = {
    "random": random_array,
    "sorted": sorted_array,
    "reversed": reversed_array,
    "nearly-sorted": nearly_sorted_array,
    "duplicates": duplicates_array,
}

SORTS = [bubble_sort, merge_sort]
SIZES = [100, 1000, 10000]
REPEATS = 5


def measure_time(sort_function, array: list) -> list:
    times = []
    expected = sorted(array)

    for _ in range(REPEATS):
        data = array.copy()

        start = perf_counter()
        result = sort_function(data)
        end = perf_counter()

        if result != expected:
            raise ValueError("Ошибка сортировки")

        times.append((end - start) * 1000)

    return times


def start_benchmark() -> None:
    with open("benchmark.txt", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(
            [
                "algorithm",
                "dataset",
                "size",
                "run_1",
                "run_2",
                "run_3",
                "run_4",
                "run_5",
                "mean_ms",
                "median_ms",
                "min_ms",
                "max_ms",
            ]
        )
        for name, generator in GENERATORS.items():
            for size in SIZES:
                array = generator(size, seed=67)

                for sort in SORTS:
                    times = measure_time(sort, array)

                    writer.writerow(
                        [
                            sort.__name__,
                            name,
                            size,
                            *times,
                            mean(times),
                            median(times),
                            min(times),
                            max(times),
                        ]
                    )

                    print(sort.__name__, name, size, round(mean(times), 4), "ms")


if __name__ == "__main__":
    start_benchmark()
