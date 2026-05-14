"""
Алгоритм: Обход графа в глубину (Depth-First Search, DFS)
Тип структуры данных: Граф (список смежности), стек
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Обход всех вершин графа по принципу «идти как можно дальше,
    затем возвращаться». Применяется для поиска компонент связности,
    обнаружения циклов, топологической сортировки.

Сложность:
    Временная: O(V + E)
    Пространственная: O(V)

ГОСТ 19.701-90 — Описание блок-схемы (итеративный DFS):
    1. НАЧАЛО
    2. visited = {}; stack = [start]; order = []
    3. Условие: stack не пуст?
    4.   НЕТ -> Вывод order, КОНЕЦ
    5.   ДА -> vertex = stack.pop()
    6.         Условие: vertex в visited?
    7.           ДА -> Перейти к шагу 3
    8.           НЕТ -> visited.add(vertex); order.append(vertex)
    9.                  Цикл по соседям (обратный порядок):
    10.                   Условие: сосед не в visited?
    11.                     ДА -> stack.append(сосед)
    12.                  Перейти к шагу 3
"""


def dfs(graph: dict, start) -> list:
    """
    Обходит граф в глубину итеративно (через явный стек).

    Идея: кладём стартовую вершину в стек. Извлекаем, помечаем,
    кладём непосещённых соседей. Соседи в обратном порядке — чтобы
    обход шёл в натуральном порядке списка.
    """
    visited = set()
    stack = [start]
    order = []

    while stack:
        vertex = stack.pop()

        if vertex in visited:
            continue

        visited.add(vertex)
        order.append(vertex)

        for neighbor in reversed(graph.get(vertex, [])):
            if neighbor not in visited:
                stack.append(neighbor)

    return order


def dfs_recursive(graph: dict, start, visited: set = None) -> list:
    """Рекурсивная версия DFS — нагляднее показывает структуру алгоритма."""
    if visited is None:
        visited = set()

    visited.add(start)
    order = [start]

    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            order.extend(dfs_recursive(graph, neighbor, visited))

    return order


if __name__ == "__main__":
    print("=== Обход графа в глубину (DFS) ===")

    graph = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 4],
        4: [2, 3, 6],
        5: [2],
        6: [4],
    }

    start_vertex = 1
    print(f"Граф: {graph}")
    print(f"Стартовая вершина: {start_vertex}")
    print(f"\nПорядок обхода (итеративный): {dfs(graph, start_vertex)}")
    print(f"Порядок обхода (рекурсивный): {dfs_recursive(graph, start_vertex)}")
