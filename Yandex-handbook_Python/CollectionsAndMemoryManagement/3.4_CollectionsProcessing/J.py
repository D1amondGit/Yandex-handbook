import itertools
n = int(input())
print("А Б В")
for i in itertools.product([i for i in range(1, n - 1)], repeat=3):
    if sum(i) == n:
        print(*i)