from src.algopack.generators import (
    duplicates_array,
    nearly_sorted_array,
    random_array,
    reversed_array,
    sorted_array,
)


def test_generators():
    generators = [
        random_array,
        sorted_array,
        reversed_array,
        nearly_sorted_array,
        duplicates_array,
    ]

    for generator in generators:
        first = generator(100, seed=42)
        second = generator(100, seed=42)

        assert first == second
        assert len(first) == 100
