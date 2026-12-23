def sum_numbers(*args: float) -> float:
    """Возвращает сумму произвольного количества чисел.

    Args:
        *args: Числовые аргументы для суммирования.

    Returns:
        Сумма переданных чисел.
    """
    return sum(args)


print(sum_numbers(1, 2, 3, 4, 5))
