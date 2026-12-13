import itertools
import string

alphabet = [symbol for symbol in string.ascii_uppercase]
exp = input()
ss = [i for i in exp.replace("(", " ( ")
      .replace(")", " ) ")
      .replace("~", " ~ ")
      .replace("->", " -> ")
      .replace("^", " ^ ").split()]
print(ss)
symbols = [i for i in ss if i in alphabet]
chars = [i for i in ss if i not in alphabet]
ssymbols = sorted(set(symbols))

print(" ".join(ssymbols) + " F")
for i in itertools.product([0, 1], repeat=len(ssymbols)):
    s = dict(zip(ssymbols, i))
    m = []
    for k in ss:
        if k in symbols:
            m.append(s[k])
        elif k == "->":
            m.append(0 if m.pop() > s[k] else 1)



    print(*i, 1 if eval(exp) else 0)

