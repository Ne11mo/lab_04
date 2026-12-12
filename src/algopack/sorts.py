def validate_sort_input(array: list, key) -> None:
    if not isinstance(array, list):
        raise TypeError("Ожидался список")
    if key is not None and not callable(key):
        raise TypeError("Ключ должен быть функцией")


def bubble_sort(array: list, key=None) -> list:
    validate_sort_input(array, key)

    result = array.copy()
    n = len(array)
    if key is None:

        def key(x):
            return x

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if key(result[j]) > key(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


def merge(left: list, right: list, key) -> list:
    result = []

    n, m = len(left), len(right)
    l_pointer, r_pointer = 0, 0

    while l_pointer < n or r_pointer < m:
        if l_pointer == n:
            result.append(right[r_pointer])
            r_pointer += 1
        elif r_pointer == m:
            result.append(left[l_pointer])
            l_pointer += 1
        elif key(left[l_pointer]) <= key(right[r_pointer]):
            result.append(left[l_pointer])
            l_pointer += 1
        else:
            result.append(right[r_pointer])
            r_pointer += 1

    return result


def merge_sort(array: list, key=None) -> list:
    validate_sort_input(array, key)

    result = array.copy()
    if key is None:

        def key(x):
            return x

    def recursive(array: list) -> list:
        if len(array) <= 1:
            return array

        n = len(array)

        left = recursive(array[: n // 2])
        right = recursive(array[n // 2 :])

        return merge(left, right, key)

    return recursive(result)
