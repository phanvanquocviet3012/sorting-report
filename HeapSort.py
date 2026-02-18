import numpy as np
import os
import time

def heapsort(a):
    n = len(a)

    # 1) Build max-heap
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(a, i, n)

    # 2) Extract max one by one
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]   # đưa max về cuối
        _sift_down(a, 0, end)        # heap size giảm còn 'end'


def _sift_down(a, i, n):
    while True:
        left = 2 * i + 1
        right = left + 1
        largest = i

        if left < n and a[left] > a[largest]:
            largest = left
        if right < n and a[right] > a[largest]:
            largest = right

        if largest == i:
            break

        a[i], a[largest] = a[largest], a[i]
        i = largest




datasets = {}

for filename in os.listdir("data"):
    if filename.endswith(".npy"):
        name = filename.replace(".npy","")
        datasets[name] = np.load(f"data/{filename}")


for name, data in datasets.items():
    print(f"Sorting {name}...")
    start = time.perf_counter()
    heapsort(data)
    end = time.perf_counter()
    print(f"Time taken: {(end - start)*1000:.1f} seconds")