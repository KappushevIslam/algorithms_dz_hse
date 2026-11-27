"""Задача. Дан список целых чисел nums и номер k. Требуется вернуть k-й по величине элемент.
Сортировка списка запрещена условием.

Идея. Шаг 1 проверяет границы k и пустой вход. Шаг 2 сканирует значения по одному.
Шаг 3 держит минимум рассмотренных кандидатов в корне кучи. Шаг 4 удаляет минимум при превышении размера k.
Шаг 5 возвращает корень после завершения сканирования.

Структуры. Список heap хранит до k значений в порядке кучи. Мини куча размера k держит кандидатов на ответ.
Полная макси куча размера n потребовала бы O(n) памяти при том же проходе. Копия списка защищает вход от изменений.
Граница k отсчитывается от 1. Допустим отрезок 1 len(nums). Нарушение границы и пустой вход дают ValueError с сообщением.
Дубликаты хранятся как отдельные записи. Корень кучи размера k равен k-му по величине при любом числе повторов.
"""
# Сложность времени: O(n log k) при любом входе.
# Сложность памяти: O(k) под кучу размера k.
# Обоснование: сканирование выполняет n итераций. Каждая вставка и удаление стоят O(log k). Размер кучи ограничен числом k.
# Качество: при k равном 1 затраты сводятся к O(n) времени и O(1) памяти. При k равном n оценка совпадает с построением кучи из всего входа.

import heapq


def _sift_up(heap: list[int], pos: int) -> None:
    # подъем восстанавливает порядок кучи после вставки в конец
    while pos > 0:
        parent = (pos - 1) // 2
        if heap[pos] < heap[parent]:
            heap[pos], heap[parent] = heap[parent], heap[pos]
            pos = parent
        else:
            break


def _sift_down(heap: list[int], pos: int) -> None:
    # спуск восстанавливает порядок кучи после замены корня
    size = len(heap)
    while True:
        left = 2 * pos + 1
        right = 2 * pos + 2
        smallest = pos
        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right
        if smallest == pos:
            break
        heap[pos], heap[smallest] = heap[smallest], heap[pos]
        pos = smallest


def kth_largest(nums: list[int], k: int) -> int:
    if not nums or k < 1 or k > len(nums):
        raise ValueError("k вне допустимого диапазона")
    # копия фиксирует вход для проверки сохранения порядка
    data = list(nums)
    heap: list[int] = []
    for value in data:
        heap.append(value)
        _sift_up(heap, len(heap) - 1)
        # удаление минимума удерживает размер в границе k
        if len(heap) > k:
            last = heap.pop()
            heap[0] = last
            _sift_down(heap, 0)
    return heap[0]


def kth_largest_heapq(nums: list[int], k: int) -> int:
    if not nums or k < 1 or k > len(nums):
        raise ValueError("k вне допустимого диапазона")
    # копия фиксирует вход для проверки сохранения порядка
    data = list(nums)
    heap: list[int] = []
    for value in data:
        heapq.heappush(heap, value)
        # удаление минимума удерживает размер в границе k
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


if __name__ == "__main__":
    print(kth_largest([3, 2, 1, 5, 6, 4], 2))
    print(kth_largest_heapq([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
