from typing import Iterable, Sequence


def calc_avg(numbers: Iterable[float]) -> float:
    """Вычисляет среднее арифметическое последовательности чисел.

    Args:
        numbers: Итерируемая коллекция чисел.

    Returns:
        Среднее значение или 0.0, если коллекция пуста.
    """
    numbers = list(numbers)
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
def fmt_fio(parts: Sequence[str], capitalize: bool = True) -> str:
    """Форматирует ФИО из списка частей.

    Args:
        parts: Список частей ФИО (фамилия, имя, отчество).
        capitalize: Если True — приводит части к виду «С заглавной».

    Returns:
        Отформатированная строка ФИО.
    """
    fio = " ".join(parts)
    if capitalize:
        return fio.title()
    return fio
def filter_scores(
    data_dict: dict[str, float], min_value: float
) -> dict[str, float]:
    """Фильтрует словарь оценок по минимальному значению.

    Args:
        data_dict: Словарь «предмет — оценка».
        min_value: Минимальный порог для включения в результат.

    Returns:
        Новый словарь с оценками не ниже min_value.
    """
    result = {}
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
    return result
print(calc_avg([10, 20, 30, 40]))
print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))

scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
