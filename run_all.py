"""
Запуск всех алгоритмов и демонстрация их работы.
ГОСТ 19.404-79: исполнение программы.
"""

import subprocess
import sys
import os
import time

ALGORITHMS = [
    ("МАССИВЫ", [
        ("array_bubble_sort.py",  "Пузырьковая сортировка"),
        ("array_binary_search.py","Бинарный поиск"),
        ("array_find_min_max.py", "Поиск минимума и максимума"),
    ]),
    ("СПИСКИ", [
        ("list_stack.py",   "Стек на основе связного списка"),
        ("list_queue.py",   "Очередь на основе связного списка"),
        ("list_reverse.py", "Разворот связного списка"),
    ]),
    ("ГРАФЫ", [
        ("graph_bfs.py",      "Обход в ширину (BFS)"),
        ("graph_dfs.py",      "Обход в глубину (DFS)"),
        ("graph_dijkstra.py", "Алгоритм Дейкстры"),
    ]),
]

WIDTH = 62

def line(char="="):
    print(char * WIDTH)

def run_algorithm(filename: str, title: str) -> tuple:
    """Запускает один алгоритм, возвращает (успех, время_мс)."""
    line()
    print(f"  {title}")
    print(f"  Файл: {filename}")
    line()

    script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    start = time.perf_counter()
    result = subprocess.run(
        [sys.executable, script_path],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    elapsed_ms = (time.perf_counter() - start) * 1000

    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(f"[ОШИБКА]\n{result.stderr}", end="")

    status = "OK" if result.returncode == 0 else "ОШИБКА"
    print(f"  [ {status} | {elapsed_ms:.1f} мс ]\n")
    return result.returncode == 0, elapsed_ms


def main():
    line("*")
    print(f"  {'ДЕМОНСТРАЦИЯ ВСЕХ АЛГОРИТМОВ':^{WIDTH-4}}")
    print(f"  {'ГОСТ 19.404-79 — Пояснительная записка: исполнение':^{WIDTH-4}}")
    line("*")
    print()

    results = []
    total_start = time.perf_counter()

    for section_title, algorithms in ALGORITHMS:
        line("-")
        print(f"  РАЗДЕЛ: {section_title}")
        line("-")
        print()

        for filename, title in algorithms:
            ok, ms = run_algorithm(filename, title)
            results.append((title, ok, ms))

    total_ms = (time.perf_counter() - total_start) * 1000

    # Итоговая сводка
    line("*")
    print(f"  {'ИТОГОВАЯ СВОДКА':^{WIDTH-4}}")
    line("*")
    ok_count  = sum(1 for _, ok, _ in results if ok)
    err_count = len(results) - ok_count
    for title, ok, ms in results:
        mark = "OK  " if ok else "FAIL"
        short = title[:38]
        print(f"  [{mark}]  {short:<38}  {ms:>6.1f} мс")
    line("-")
    print(f"  Всего: {len(results)}  |  Успешно: {ok_count}  |  Ошибок: {err_count}  |  Время: {total_ms:.1f} мс")
    line("*")


if __name__ == "__main__":
    main()
