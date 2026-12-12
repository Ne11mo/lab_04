def validate_input_for_fast_pow(base, exponent):
    if type(base) is not int or type(exponent) is not int:
        raise TypeError("Основание и степень должны быть целые числа")
    if base == 0 and exponent < 0:
        raise ZeroDivisionError("Нельзя возвести ноль в отрицательную степень")


def fast_pow_recursive(base: int, exponent: int) -> int | float:
    validate_input_for_fast_pow(base, exponent)

    def recursive(exponent: int) -> int:
        if exponent == 0:
            return 1

        if exponent % 2 == 0:
            half_pow = recursive(exponent // 2)
            return half_pow * half_pow
        else:
            return base * recursive(exponent - 1)

    result = recursive(abs(exponent))
    return 1 / result if exponent < 0 else result


def fast_pow_iterative(base: int, exponent: int) -> int | float:
    validate_input_for_fast_pow(base, exponent)

    negative_exponent = exponent < 0
    exponent = abs(exponent)
    result = 1

    while exponent > 0:
        if exponent % 2 == 0:
            base *= base
            exponent //= 2
        else:
            result *= base
            exponent -= 1

    return 1 / result if negative_exponent else result
