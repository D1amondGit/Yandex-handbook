import itertools
from itertools import product, repeat

n = int(input())
for i in range(1, n + 1):
    print(*(k * j for k, j in product([i], [i for i in range(1, n + 1)])))