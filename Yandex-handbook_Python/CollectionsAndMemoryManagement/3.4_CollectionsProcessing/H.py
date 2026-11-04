from itertools import *
n = int(input())
porridge = [x for x in range(n) for x in input().split()]
r = int(input())
i = 0
for letter in cycle(porridge):
    if i < r:
        print(letter)
        i += 1
    else:
        break