"""Задача. Отсортировать список целых чисел по возрастанию методом пирамиды.

Идея. Шаг 1 строит макс кучу просеиванием вниз от середины к корню.
Шаг 2 извлекает максимум обменом корня с последним элементом кучи.
Шаг 3 сужает кучу и восстанавливает свойство кучи просеиванием нового корня.

Структуры. Список хранит вход и результат на месте. Индексация с нуля дает
детей 2*i+1 и 2*i+2 и родителя (i-1)//2. Возврат того же списка фиксирует
контракт изменения на месте. Обмен в суффикс сохраняет O(1) памяти вместо
выделения выхода. Копия merge_sort из homework_6/compare нужна для
автономности папки Stepik.
"""
# Сложность времени: O(n log n) в худшем, среднем и лучшем случае.
# Сложность памяти: O(1) для heapsort и O(n) для merge_sort вместе со стеком глубины log n.
# Обоснование: построение кучи снизу вверх стоит O(n), далее n извлечений с просеиванием O(log n) дают O(n log n), слияние делит уровни глубины log n с линейным проходом уровня.
# Качество: куча хранится в том же массиве без вырожденных форм, слияние устойчиво, пирамидальная сортировка переупорядочивает равные элементы.
import random
import time
from collections.abc import Callable


def _sift_down(a: list[int], root: int, size: int) -> None:
    # цикл держит индекс текущего узла
    while True:
        left = 2 * root + 1
        right = 2 * root + 2
        largest = root
        # левый ребенок сравнивается с текущим максимумом
        if left < size and a[left] > a[largest]:
            largest = left
        # правый ребенок сравнивается с текущим максимумом
        if right < size and a[right] > a[largest]:
            largest = right
        # выход при соблюдении свойства кучи
        if largest == root:
            return
        # обмен ставит больший элемент выше
        a[root], a[largest] = a[largest], a[root]
        root = largest


def heapsort(arr: list[int]) -> list[int]:
    n = len(arr)
    # построение стартует с последнего родителя
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, i, n)
    # извлечение ставит максимум в конец суффикса
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        # просеивание чинит кучу размера end
        _sift_down(arr, 0, end)
    return arr


def _merge(left: list[int], right: list[int]) -> list[int]:
    i = 0
    j = 0
    merged: list[int] = []
    # цикл выбирает меньший из текущих голов
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # остаток одной половины дописывается целиком
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# Копия из homework_6/compare/solution.py для автономности папки Stepik.
def merge_sort(data: list[int]) -> list[int]:
    # отрезок длины ноль или один уже отсортирован
    if len(data) <= 1:
        return list(data)
    # середина делит список на равные половины
    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])
    return _merge(left, right)


def _measure(fn: Callable[[list[int]], object], data: list[int]) -> float:
    # лучший из трех прогонов убирает шум планировщика
    best = float("inf")
    for _ in range(3):
        start = time.perf_counter()
        fn(list(data))
        best = min(best, time.perf_counter() - start)
    return best


if __name__ == "__main__":
    demo = [4, 1, 3, 2, 6, 5]
    print(heapsort(list(demo)))
    rng = random.Random(42)
    sizes = [1000, 5000, 20000]
    print("size heapsort sorted merge_sort")
    for size in sizes:
        base = [rng.randint(-100000, 100000) for _ in range(size)]
        t_heap = _measure(heapsort, base)
        t_sorted = _measure(sorted, base)
        t_merge = _measure(merge_sort, base)
        print(f"{size} {t_heap:.6f} {t_sorted:.6f} {t_merge:.6f}")
