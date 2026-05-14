"""
Алгоритм: Очередь на основе связного списка
Тип структуры данных: Односвязный список (Queue / FIFO)
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Реализация структуры данных «очередь» (First In — First Out)
    с операциями enqueue (добавить в конец) и dequeue (извлечь из начала).

Сложность:
    enqueue / dequeue: O(1)
    Пространственная: O(n)

ГОСТ 19.701-90 — Описание блок-схемы (enqueue):
    1. НАЧАЛО
    2. Ввод value; создать Node(value)
    3. Условие: очередь пуста?
    4.   ДА -> head = tail = Node
    5.   НЕТ -> tail.next = Node; tail = Node
    6. size += 1
    7. КОНЕЦ

ГОСТ 19.701-90 — Описание блок-схемы (dequeue):
    1. НАЧАЛО
    2. Условие: очередь пуста?
    3.   ДА -> Ошибка, КОНЕЦ
    4.   НЕТ -> value = head.value; head = head.next
    5.          Условие: head == None? -> tail = None
    6.          size -= 1; Вернуть value
    7. КОНЕЦ
"""


class _Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    """Очередь на основе связного списка (FIFO)."""

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, value) -> None:
        """Добавляет элемент в конец очереди."""
        node = _Node(value)
        if self._tail is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        """Извлекает и возвращает элемент из начала очереди."""
        if self.is_empty():
            raise IndexError("Очередь пуста — нечего извлекать")
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return value

    def front(self):
        """Возвращает первый элемент без извлечения."""
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self._head.value

    def is_empty(self) -> bool:
        return self._head is None

    def size(self) -> int:
        return self._size

    def __repr__(self) -> str:
        elements = []
        current = self._head
        while current:
            elements.append(str(current.value))
            current = current.next
        return f"Queue([{' -> '.join(elements)}])"


if __name__ == "__main__":
    print("=== Очередь на основе связного списка ===")

    q = Queue()
    print(f"Пустая очередь: {q}")

    for val in ["A", "B", "C", "D", "E"]:
        q.enqueue(val)
        print(f"enqueue({val}) -> {q}")

    print(f"\nПервый элемент (front): {q.front()}")
    print(f"Размер: {q.size()}")

    print("\nИзвлечение элементов:")
    while not q.is_empty():
        print(f"dequeue() -> '{q.dequeue()}',  очередь: {q}")
