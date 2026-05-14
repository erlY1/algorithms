"""
Алгоритм: Обход графа в ширину (Breadth-First Search, BFS)
Тип структуры данных: Граф (список смежности), очередь
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Обход всех вершин графа уровень за уровнем. Позволяет найти
    кратчайший путь (по числу рёбер) в невзвешенном графе.

Сложность:
    Временная: O(V + E)
    Пространственная: O(V)

ГОСТ 19.701-90 — Описание блок-схемы:
    1. НАЧАЛО
    2. visited = {start}; queue = [start]; order = []
    3. Условие: queue не пуста?
    4.   НЕТ -> Вывод order, КОНЕЦ
    5.   ДА -> vertex = queue.popleft(); order.append(vertex)
    6.         Цикл по соседям vertex:
    7.           Условие: сосед не в visited?
    8.             ДА -> visited.add(сосед); queue.append(сосед)
    9.           Перейти к шагу 3
"""

from collections import deque


def bfs(graph: dict, start) -> tuple:
    """
    Обходит граф в ширину, начиная с заданной вершины.

    Идея: очередь (FIFO). Кладём стартовую вершину, затем на каждом
    шаге извлекаем вершину и кладём всех её непосещённых соседей.
    Обход идёт «волнами» — сначала ближайшие, потом следующие.

    Returns:
        Кортеж (порядок обхода, словарь расстояний от start)
    """
    visited = {start}
    queue = deque([start])
    order = []
    distances = {start: 0}

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                distances[neighbor] = distances[vertex] + 1

    return order, distances


if __name__ == "__main__":
    print("=== Обход графа в ширину (BFS) ===")

    graph = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 4],
        4: [2, 3, 6],
        5: [2],
        6: [4],
    }

    start_vertex = 1
    traversal_order, dist = bfs(graph, start_vertex)

    print(f"Граф: {graph}")
    print(f"Стартовая вершина: {start_vertex}")
    print(f"Порядок обхода: {traversal_order}")
    print(f"\nРасстояния от вершины {start_vertex}:")
    склонение = {1: "ребро", 2: "ребра", 3: "ребра", 4: "ребра"}
    for vertex, d in sorted(dist.items()):
        слово = склонение.get(d, "рёбер")
        print(f"  до вершины {vertex}: {d} {слово}")
