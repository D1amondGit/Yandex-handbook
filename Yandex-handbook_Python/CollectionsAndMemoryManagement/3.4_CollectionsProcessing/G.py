from itertools import combinations
n = int(input())
names = [i for i in range(n) for i in input().split()]
[print(f"{i} - {a}") for i, a in combinations(names, 2)]