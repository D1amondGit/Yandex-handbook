from sys import stdin
word_set = set()
for line in stdin:
    for word in line.rstrip("\n").split():
        if word.lower() == word[::-1].lower():
            word_set.add(word)
for i in sorted(word_set):
    print(i)