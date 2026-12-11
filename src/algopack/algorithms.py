def fast_pow_recursion(base: int, exponent: int):
    if exponent == 0:
        return 1
    if exponent % 2 == 0:
        return base * fast_pow_recursion(base, exponent // 2)
    else:
        return base * fast_pow_recursion(base, exponent - 1)

