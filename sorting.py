import time
import random


def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def binary_insertion_sort(arr):
    for i in range(1, len(arr)):
        val = arr[i]
        low, high = 0, i - 1
        while low <= high:
            mid = (low + high) // 2
            if val < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1
        for j in range(i, low, -1):
            arr[j] = arr[j - 1]
        arr[low] = val
    return arr


if __name__ == "__main__":
    # 1. Генерируем 20 чисел для показа (пункт 2.3 задания)
    small_data = [random.randint(1, 100) for _ in range(20)]
    print(f"Исходные 20 чисел: {small_data}")
    print(f"После Bubble Sort: {bubble_sort(small_data.copy())}")

    # 2. Сравнение времени на 10 000 чисел (пункт 2.2 задания)
    large_data = [random.randint(1, 100000) for _ in range(10000)]

    start = time.time()
    bubble_sort(large_data.copy())
    print(f"\nВремя Bubble Sort (10k): {time.time() - start:.4f} сек")

    start = time.time()
    binary_insertion_sort(large_data.copy())
    print(f"Время Binary Sort (10k): {time.time() - start:.4f} сек")