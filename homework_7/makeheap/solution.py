"""Задача. Построение мин кучи из произвольного массива длины n.
Результат удовлетворяет свойству кучи для всех индексов.

Идея. Вариант makeheap_n_log_n вставляет элементы по одному подъемом вверх.
Вариант makeheap обрабатывает внутренние узлы спуском вниз от середины к корню.
Мутация на месте с возвратом того же списка принята в решении.
Нумерация с нуля с родителем (i-1)//2 и детьми 2*i+1 и 2*i+2 дает доступ по индексу без дополнительной памяти.

Структуры. Хранение идет в списке длины n без дополнительных структур.
Индексы хранят позиции родителя и потомков при просеивании.
"""
# Сложность времени: makeheap_n_log_n O(n log n), makeheap O(n) в худшем случае.
# Сложность памяти: O(1) дополнительной памяти при работе на месте.
# Обоснование: подъем стоит O(log n) для n элементов, спуск суммарно дает линейную сумму по уровням высоты.
# Качество: высота кучи равна floor(log2 n), фактор загрузки списка равен 1, сжатие отсутствует.

import random
import time
from collections.abc import Callable


def _sift_up(arr: list[int], index: int) -> None:
    child: int = index
    # Цикл идет вверх пока нарушено свойство кучи.
    while child > 0:
        parent: int = (child - 1) // 2
        if arr[child] < arr[parent]:
            arr[child], arr[parent] = arr[parent], arr[child]
            child = parent
        else:
            break


def _sift_down(arr: list[int], index: int, size: int) -> None:
    parent: int = index
    # Цикл идет вниз пока один из детей меньше родителя.
    while True:
        left: int = 2 * parent + 1
        right: int = 2 * parent + 2
        smallest: int = parent
        if left < size and arr[left] < arr[smallest]:
            smallest = left
        if right < size and arr[right] < arr[smallest]:
            smallest = right
        if smallest == parent:
            break
        arr[parent], arr[smallest] = arr[smallest], arr[parent]
        parent = smallest


def makeheap_n_log_n(arr: list[int]) -> list[int]:
    for i in range(len(arr)):
        _sift_up(arr, i)
    return arr


def makeheap(arr: list[int]) -> list[int]:
    # Начало с n//2-1 пропускает листья без детей.
    for i in range(len(arr) // 2 - 1, -1, -1):
        _sift_down(arr, i, len(arr))
    return arr


def _best_of_three(fn: Callable[[list[int]], list[int]], base: list[int]) -> float:
    # Лучший из трех прогонов убирает шум планировщика.
    best = float("inf")
    for _ in range(3):
        candidate = list(base)
        start = time.perf_counter()
        fn(candidate)
        best = min(best, time.perf_counter() - start)
    return best


if __name__ == "__main__":
    rng: random.Random = random.Random(42)
    random_input: list[int] = [rng.randint(0, 1000000) for _ in range(20000)]
    # Убывающий вход дает худший случай для подъема.
    descending_input: list[int] = list(range(20000, 0, -1))
    for label, base in (("random", random_input), ("descending", descending_input)):
        time_nlogn = _best_of_three(makeheap_n_log_n, base)
        time_linear = _best_of_three(makeheap, base)
        print(f"{label} makeheap_n_log_n {time_nlogn:.6f} s makeheap {time_linear:.6f} s")
