"""
Алгоритм: Разворот связного списка
Тип структуры данных: Односвязный список
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Разворот односвязного списка «на месте» без создания нового списка,
    путём переориентации указателей next каждого узла.

Сложность:
    Временная: O(n)
    Пространственная: O(1)

ГОСТ 19.701-90 — Описание блок-схемы:
    1. НАЧАЛО
    2. prev = None, current = head
    3. Условие: current != None?
    4.   НЕТ -> Вернуть prev, КОНЕЦ
    5.   ДА -> next_node = current.next
    6.         current.next = prev
    7.         prev = current
    8.         current = next_node
    9.         Перейти к шагу 3
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def build_list(values: list) -> Node:
    """Создаёт связный список из Python-списка."""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for val in values[1:]:
        current.next = Node(val)
        current = current.next
    return head


def list_to_array(head: Node) -> list:
    """Преобразует связный список в Python-список."""
    result = []
    current = head
    while current:
        result.append(current.value)
        current = current.next
    return result


def reverse_linked_list(head: Node) -> Node:
    """
    Разворачивает связный список на месте, переориентируя указатели.

    Идея: проходим по списку, для каждого узла разворачиваем его
    ссылку next назад. Три «скользящих» указателя: prev, current, next_node.
    """
    prev = None
    current = head

    while current is not None:
        next_node = current.next   # сохраняем следующий, пока не потеряли
        current.next = prev        # разворачиваем стрелку назад
        prev = current             # сдвигаем prev вперёд
        current = next_node        # сдвигаем current вперёд

    # prev теперь стоит на бывшем последнем узле — он новая голова
    return prev


if __name__ == "__main__":
    print("=== Разворот связного списка ===")

    values = [1, 2, 3, 4, 5, 6, 7]
    head = build_list(values)
    print(f"Исходный список:    {list_to_array(head)}")

    reversed_head = reverse_linked_list(head)
    print(f"Развёрнутый список: {list_to_array(reversed_head)}")

    print("\nДополнительные случаи:")
    print(f"Пустой список:      {list_to_array(reverse_linked_list(None))}")
    print(f"Один элемент [42]:  {list_to_array(reverse_linked_list(build_list([42])))}")
    print(f"Два элемента [1,2]: {list_to_array(reverse_linked_list(build_list([1, 2])))}")
