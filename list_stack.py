"""
Алгоритм: Стек на основе связного списка
Тип структуры данных: Односвязный список (Stack / LIFO)
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Реализация структуры данных «стек» (Last In — First Out)
    на основе связного списка с операциями push, pop, peek.

Сложность:
    push / pop / peek: O(1)
    Пространственная: O(n)

ГОСТ 19.701-90 — Описание блок-схемы (операция push):
    1. НАЧАЛО
    2. Ввод value
    3. Создать новый узел Node(value)
    4. Node.next = top
    5. top = Node
    6. size += 1
    7. КОНЕЦ

ГОСТ 19.701-90 — Описание блок-схемы (операция pop):
    1. НАЧАЛО
    2. Условие: стек пуст?
    3.   ДА → Ошибка «Стек пуст», КОНЕЦ
    4.   НЕТ → value = top.value
    5.          top = top.next
    6.          size -= 1
    7.          Вернуть value
    8. КОНЕЦ
"""


class _Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    """Стек на основе связного списка (LIFO)."""

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value) -> None:
        """Добавляет элемент на вершину стека."""
        node = _Node(value)
        node.next = self._top
        self._top = node
        self._size += 1

    def pop(self):
        """Извлекает и возвращает элемент с вершины стека."""
        if self.is_empty():
            raise IndexError("Стек пуст — нечего извлекать")
        value = self._top.value
        self._top = self._top.next
        self._size -= 1
        return value

    def peek(self):
        """Возвращает верхний элемент без извлечения."""
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self._top.value

    def is_empty(self) -> bool:
        return self._top is None

    def size(self) -> int:
        return self._size

    def __repr__(self) -> str:
        elements = []
        current = self._top
        while current:
            elements.append(str(current.value))
            current = current.next
        return f"Stack(top->[{', '.join(elements)}])"


if __name__ == "__main__":
    print("=== Стек на основе связного списка ===")

    s = Stack()
    print(f"Пустой стек: {s}, размер: {s.size()}")

    for val in [10, 20, 30, 40, 50]:
        s.push(val)
        print(f"push({val}) -> {s}")

    print(f"\nВершина (peek): {s.peek()}")
    print(f"Размер: {s.size()}")

    print("\nИзвлечение элементов:")
    while not s.is_empty():
        print(f"pop() -> {s.pop()},  стек: {s}")
