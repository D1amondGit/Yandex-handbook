import itertools
from itertools import chain
n = int(input())
a = list(chain(a for i in range(n) for a in input().split(", ")))
a.sort()
[print(" ".join(i)) for i in itertools.permutations(a, r=3)]
