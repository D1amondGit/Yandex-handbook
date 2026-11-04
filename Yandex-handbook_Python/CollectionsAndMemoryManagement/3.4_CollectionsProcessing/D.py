from itertools import accumulate
s = [a + " " for a in input().split()]
print(*accumulate(s), sep="\n")