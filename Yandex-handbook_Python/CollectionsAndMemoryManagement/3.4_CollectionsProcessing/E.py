from itertools import chain
a = list(chain(input().split(", "), input().split(", "), input().split(", ")))
a.sort()
[print(f"{i + 1}. {food}") for i, food in enumerate(a)]
