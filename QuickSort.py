import numpy as np
import os
import time

def quicksort(a):
    n = len(a)
    if n <= 1:
        return

    stack = [(0, n - 1)]
    while stack:
        low, high = stack.pop()
        if low >= high:
            continue

        p = _partition_median3(a, low, high)

        # Push đoạn lớn trước để stack nhỏ hơn
        left_size = (p - 1) - low
        right_size = high - (p + 1)

        if left_size > right_size:
            if low < p - 1:
                stack.append((low, p - 1))
            if p + 1 < high:
                stack.append((p + 1, high))
        else:
            if p + 1 < high:
                stack.append((p + 1, high))
            if low < p - 1:
                stack.append((low, p - 1))


def _partition_median3(a, low, high):
    mid = (low + high) // 2

    # Sắp xếp 3 phần tử a[low], a[mid], a[high]
    if a[low] > a[mid]:
        a[low], a[mid] = a[mid], a[low]
    if a[low] > a[high]:
        a[low], a[high] = a[high], a[low]
    if a[mid] > a[high]:
        a[mid], a[high] = a[high], a[mid]

    # Lúc này a[mid] là median -> đưa về cuối làm pivot
    a[mid], a[high] = a[high], a[mid]
    pivot = a[high]

    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1




datasets = {}

for filename in os.listdir("data"):
    if filename.endswith(".npy"):
        name = filename.replace(".npy","")
        datasets[name] = np.load(f"data/{filename}")


for name, data in datasets.items():
    print(f"Sorting {name}...")
    start = time.perf_counter()
    quicksort(data)
    end = time.perf_counter()
    print(f"Time taken: {(end - start)*1000:.1f} seconds")