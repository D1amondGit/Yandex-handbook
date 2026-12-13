from sys import stdin
lines = stdin.readlines()
heights_past = [int(a[1]) for a in [line.split() for line in lines]]
heights_current = [int(a[2].rstrip("\n")) for a in [line.split() for line in lines]]
print(round((sum(heights_current) - sum(heights_past)) / len(heights_past)))