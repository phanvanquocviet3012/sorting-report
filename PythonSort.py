import numpy as np
import os
import time


datasets = {}

for filename in os.listdir("data"):
    if filename.endswith(".npy"):
        name = filename.replace(".npy","")
        datasets[name] = np.load(f"data/{filename}")


for name, data in datasets.items():
    print(f"Sorting {name}...")
    start = time.perf_counter()
    np.sort(data)
    end = time.perf_counter()
    print(f"Time taken: {(end - start)*1000:.1f} seconds")