import itertools
suits = {"буби": "бубен",
         "пики": "пик",
         "трефы": "треф",
         "черви": "червей"}
rates = ["10", "2", "3", "4", "5", "6", "7", "8", "9", "валет", "дама", "король", "туз"]
suit = input()
rate = input()
prediction = input()
chunk = 2
isP = False
cards = sorted(f"{f} {r}" for f in rates for r in suits.values() if f != rate)
for i in (itertools.combinations(cards, 3)):
    if any(suits[suit] in card for card in i):
        if isP:
            print(", ".join(i))
            exit()
        elif ", ".join(i) == prediction:
            isP = True
