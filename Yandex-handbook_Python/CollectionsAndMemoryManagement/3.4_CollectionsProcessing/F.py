from itertools import *
suit = input()
suits = ["пик", "треф", "бубен", "червей"]
nums = [2, 3, 4, 5, 6, 7, 8, 9, 10, "валет", "дама", "король", "туз"]
for i in product(nums, suits):
    if i[1] != suit:
        print(f"{i[0]} {i[1]}")