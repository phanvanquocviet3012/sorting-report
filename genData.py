import numpy as np
import os

N = 1000000
np.random.seed(42)
os.makedirs("data",exist_ok=True)

datasets = {}


float_random = np.random.uniform(0,1000000,N)

datasets["01_sorted_asc"] = np.sort(float_random)
datasets["02_sorted_deasc"] = np.sort(float_random)[::-1]
datasets["03_random_1"] = np.random.uniform(0, 1_000_000, N)
datasets["04_random_2"] = np.random.uniform(0, 1_000_000, N)
datasets["05_random_3"] = np.random.uniform(0, 1_000_000, N)

datasets["06_random_1"] = np.random.randint(0, 1_000_000, N)
datasets["07_random_2"] = np.random.randint(0, 1_000_000, N)
datasets["08_random_3"] = np.random.randint(0, 1_000_000, N)
datasets["09_random_4"] = np.random.randint(0, 1_000_000, N)
datasets["10_random_5"] = np.random.randint(0, 1_000_000, N)

for name,data in datasets.items():
    np.save(f"data/{name}.npy",data)