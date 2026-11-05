from itertools import chain
n = int(input())
a = list(chain(a for i in range(n) for a in input().split(", ")))
a.sort()
[print(f"{i + 1}. {food}") for i, food in enumerate(a)]
