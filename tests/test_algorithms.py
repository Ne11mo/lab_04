import pytest

from src.algopack.algorithms import fast_pow_iterative, fast_pow_recursive

pytestmark = pytest.mark.parametrize("power", [fast_pow_recursive, fast_pow_iterative])


@pytest.mark.parametrize(
    "base,exponent",
    [
        (2, 10),
        (2, 3),
        (0, 0),
        (0, 3),
        (8, 0),
        (-3, 3),
        (-3, 4),
        (-2, -3),
        (3, -4),
        (2, 1000),
    ],
)
def test_power(power, base, exponent):
    expected = pow(base, exponent)

    if exponent < 0:
        assert power(base, exponent) == pytest.approx(expected)
    else:
        assert power(base, exponent) == expected


@pytest.mark.parametrize("args", [("2", 3), (2, 1.5), (True, 3), (1, None)])
def test_bad_type(power, args):
    with pytest.raises(TypeError):
        power(*args)


def test_zero_negative(power):
    with pytest.raises(ZeroDivisionError):
        power(0, -1)
