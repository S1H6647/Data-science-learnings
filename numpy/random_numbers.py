import numpy as np

random_num = np.random.default_rng(seed=1) # seed -> consistant result
# print(random_num.integers(low=1,high=101, size=(4,6)))

#? .uniform() -> floating numbers
# print(np.random.uniform(low=-1, high=1, size=(2,3)))

array = np.array([1,2,3,4,5])
random_num.shuffle(array)
# print(array)

animals = np.array(["🐕️", "🐈️", "🐎", "🐘", "🐇", "🐖"])
print(random_num.choice(animals, size=(3,3)))