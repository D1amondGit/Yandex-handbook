import itertools
suits = {"буби": "бубен",
         "пики": "пик",
         "трефы": "треф",
         "черви": "червей"}
rates = ["10", "2", "3", "4", "5", "6", "7", "8", "9", "валет", "дама", "король", "туз"]
suit = input()
rate = input()
chunk = 2
a = 0
for i in (itertools.product(rates, suits.values(), repeat=3)):
    if suits[suit] in i and rate not in i:
        zip_i = [iter(i)] * chunk
        v = [iter((" ".join(m)) for m in list(zip(*zip_i)))] * 3
        for t in list(zip(*v)):
            if t[0] != t[1] and t[1] != t[2] and t[0] != t[2]:
                print(", ".join(t))
                a += 1
                if a >= 10:
                    exit()