import numpy as np

rng = np.random.default_rng(seed=0)
rolls = rng.integers(1, 7, size=1000)
print("Average of", len(rolls), "rolls:", rolls.mean())