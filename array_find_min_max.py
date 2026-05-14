"""
Алгоритм: Поиск минимума и максимума в массиве
Тип структуры данных: Массив (список Python)
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Нахождение минимального и максимального значений в массиве
    за один линейный проход без использования встроенных функций.

Входные данные:
    arr — непустой список чисел

Выходные данные:
    Кортеж (минимум, максимум, индекс_мин, индекс_макс)

Сложность:
    Временная: O(n) — один проход по массиву
    Пространственная: O(1)

ГОСТ 19.701-90 — Описание блок-схемы:
    1. НАЧАЛО
    2. Ввод arr; проверка: len(arr) > 0?
    3.   НЕТ → Ошибка «Массив пуст», КОНЕЦ
    4.   ДА → min_val = max_val = arr[0]; min_idx = max_idx = 0
    5. Цикл i от 1 до len(arr)-1
    6.   Условие: arr[i] < min_val?
    7.     ДА → min_val = arr[i], min_idx = i
    8.   Условие: arr[i] > max_val?
    9.     ДА → max_val = arr[i], max_idx = i
    10. Вывод min_val, max_val, min_idx, max_idx
    11. КОНЕЦ
"""


def find_min_max(arr: list) -> tuple:
    """
    Находит минимальный и максимальный элементы массива за один проход.

    Args:
        arr: непустой список чисел

    Returns:
        Кортеж (min_value, max_value, min_index, max_index)

    Raises:
        ValueError: если передан пустой массив
    """
    if not arr:
        raise ValueError("Массив не должен быть пустым")

    min_val = arr[0]
    max_val = arr[0]
    min_idx = 0
    max_idx = 0

    for i in range(1, len(arr)):
        if arr[i] < min_val:
            min_val = arr[i]
            min_idx = i
        if arr[i] > max_val:
            max_val = arr[i]
            max_idx = i

    return min_val, max_val, min_idx, max_idx


if __name__ == "__main__":
    print("=== Поиск минимума и максимума ===")

    test_array = [42, 17, 95, 3, 68, 31, 74, 8, 56]
    print(f"Массив: {test_array}")

    mn, mx, mn_i, mx_i = find_min_max(test_array)
    print(f"Минимум: {mn} (индекс {mn_i})")
    print(f"Максимум: {mx} (индекс {mx_i})")

    print("\nДополнительные случаи:")
    print(f"Один элемент [7]:       {find_min_max([7])}")
    print(f"Все одинаковые [5,5,5]: {find_min_max([5, 5, 5])}")
    print(f"Отрицательные:          {find_min_max([-10, -3, -7, -1, -20])}")
