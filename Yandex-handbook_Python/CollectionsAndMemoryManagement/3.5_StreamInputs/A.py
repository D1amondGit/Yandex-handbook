import itertools
from sys import stdin

lines = stdin.readlines()
nums = [int(i) for i in itertools.chain.from_iterable([a.rstrip("\n").split() for a in lines])]
print(sum(nums))