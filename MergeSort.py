import numpy as np
import os
import time

def mergesort_inplace(a):
    if len(a) <= 1:
        return
    buf = [0] * len(a)
    _mergesort_range(a, buf, 0, len(a))

def _mergesort_range(a, buf, lo, hi):
    if hi - lo <= 1:
        return
    mid = (lo + hi) // 2
    _mergesort_range(a, buf, lo, mid)
    _mergesort_range(a, buf, mid, hi)
    _merge_range(a, buf, lo, mid, hi)

def _merge_range(a, buf, lo, mid, hi):
    i, j, k = lo, mid, lo
    while i < mid and j < hi:
        if a[i] <= a[j]:
            buf[k] = a[i]
            i += 1
        else:
            buf[k] = a[j]
            j += 1
        k += 1

    while i < mid:
        buf[k] = a[i]
        i += 1
        k += 1

    while j < hi:
        buf[k] = a[j]
        j += 1
        k += 1

    a[lo:hi] = buf[lo:hi]



datasets = {}

for filename in os.listdir("data"):
    if filename.endswith(".npy"):
        name = filename.replace(".npy","")
        datasets[name] = np.load(f"data/{filename}")


for name, data in datasets.items():
    print(f"Sorting {name}...")
    start = time.perf_counter()
    mergesort_inplace(data)
    end = time.perf_counter()
    print(f"Time taken: {(end - start)*1000:.1f} seconds")