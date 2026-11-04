import itertools
n = int(input())
m = int(input())
s_length = len(str(n * m))
nums = [a for a in range(1, n * m + 1)]
iters1 = [iter(nums)] * m
for i in list(zip(*iters1)):
    [print(f"{a: >{s_length}}", end=" ") for a in i]
    print()



