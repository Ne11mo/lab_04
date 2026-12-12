import pytest

from src.algopack.sorts import bubble_sort, merge_sort

pytestmark = pytest.mark.parametrize("sort", [bubble_sort, merge_sort])


@pytest.mark.parametrize(
    "data",
    [
        [],
        [7],
        [1, 2, 3],
        [4, 3, 2, 1],
        [3, 1, 3, 1],
        [-2, -10, -5],
        [0, -4, 2, -4],
        [5, 5, 5],
    ],
)
def test_sort(sort, data):
    original = data.copy()
    result = sort(data)

    assert result == sorted(original)
    assert result is not data
    assert data == original


def test_stability(sort):
    data = [("Z", 2), ("B", 1), ("A", 2), ("C", 1)]
    expected = [("B", 1), ("C", 1), ("Z", 2), ("A", 2)]

    result = sort(data, key=lambda pair: pair[1])

    assert result == expected


@pytest.mark.parametrize("data,key", [((1, 2), None), ([], 7), ([1, "x"], None)])
def test_bad_input(sort, data, key):
    with pytest.raises(TypeError):
        sort(data, key=key)
