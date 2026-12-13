import itertools

first = input()
second = input()
answer = input()

with open(first, mode="r", encoding="UTF-8") as first_file:
    with open(second, mode="r", encoding="UTF-8") as second_file:
        wordsA = set(itertools.chain.from_iterable([i.rstrip("\n").split() for i in first_file.readlines()]))
        wordsB = set(itertools.chain.from_iterable([i.rstrip("\n").split() for i in second_file.readlines()]))
        words = sorted([i for i in wordsA if i not in wordsB] + [i for i in wordsB if i not in wordsA])
        with open(answer, mode="w", encoding="UTF-8") as answer_file:
            answer_file.write("\n".join(words))