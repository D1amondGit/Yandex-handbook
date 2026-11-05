import itertools
n = int(input())
names = [a for i in range(n) for a in input().split()]
names.sort()
[print(", ".join(i)) for i in itertools.permutations(names, r=3)]