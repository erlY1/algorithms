"""
Алгоритм: Алгоритм Дейкстры (Dijkstra's Algorithm)
Тип структуры данных: Взвешенный граф, приоритетная очередь (куча)
Метод: Грамотное программирование (Literate Programming, Д. Кнут)

Назначение:
    Нахождение кратчайших путей от одной стартовой вершины до всех
    остальных в взвешенном графе с неотрицательными весами рёбер.

Сложность:
    Временная: O((V + E) * log V)
    Пространственная: O(V)

Ограничение: веса рёбер должны быть неотрицательными.

ГОСТ 19.701-90 — Описание блок-схемы:
    1. НАЧАЛО
    2. dist[start]=0; dist[все]=inf; pq=[(0, start)]
    3. Условие: pq не пуста?
    4.   НЕТ -> Вывод dist, КОНЕЦ
    5.   ДА -> (current_dist, vertex) = heappop(pq)
    6.         Условие: current_dist > dist[vertex]?
    7.           ДА -> Перейти к шагу 3 (устаревшая запись)
    8.           НЕТ -> Цикл по (neighbor, weight):
    9.                  new_dist = dist[vertex] + weight
    10.                 Условие: new_dist < dist[neighbor]?
    11.                   ДА -> dist[neighbor] = new_dist
    12.                         heappush(pq, (new_dist, neighbor))
    13.                 Перейти к шагу 3
"""

import heapq


def dijkstra(graph: dict, start) -> tuple:
    """
    Находит кратчайшие пути от стартовой вершины до всех остальных.

    Идея: «жадный» алгоритм. На каждом шаге берём ближайшую
    непосещённую вершину и «расслабляем» её рёбра — обновляем
    расстояния до соседей, если нашли путь короче.

    Returns:
        Кортеж (dist, prev):
            dist — словарь кратчайших расстояний
            prev — словарь предшественников для восстановления пути
    """
    dist = {vertex: float('inf') for vertex in graph}
    dist[start] = 0
    prev = {vertex: None for vertex in graph}
    priority_queue = [(0, start)]

    while priority_queue:
        current_dist, vertex = heapq.heappop(priority_queue)

        # Пропускаем устаревшие записи в очереди
        if current_dist > dist[vertex]:
            continue

        for neighbor, weight in graph.get(vertex, []):
            new_dist = dist[vertex] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = vertex
                heapq.heappush(priority_queue, (new_dist, neighbor))

    return dist, prev


def restore_path(prev: dict, start, end) -> list:
    """Восстанавливает кратчайший путь из словаря предшественников."""
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = prev[current]
    path.reverse()
    return path if path[0] == start else []


if __name__ == "__main__":
    print("=== Алгоритм Дейкстры (кратчайший путь) ===")

    graph = {
        'A': [('B', 2), ('C', 6)],
        'B': [('D', 1), ('E', 3)],
        'C': [('D', 1)],
        'D': [('E', 4)],
        'E': [],
    }

    start_vertex = 'A'
    distances, predecessors = dijkstra(graph, start_vertex)

    print(f"Стартовая вершина: {start_vertex}")
    print(f"\nКратчайшие расстояния от '{start_vertex}':")
    for vertex, d in sorted(distances.items()):
        print(f"  до '{vertex}': {d}")

    print(f"\nКратчайшие пути от '{start_vertex}':")
    for vertex in sorted(graph.keys()):
        if vertex != start_vertex:
            path = restore_path(predecessors, start_vertex, vertex)
            path_str = ' -> '.join(path) if path else 'нет пути'
            print(f"  до '{vertex}': {path_str}  (длина: {distances[vertex]})")
