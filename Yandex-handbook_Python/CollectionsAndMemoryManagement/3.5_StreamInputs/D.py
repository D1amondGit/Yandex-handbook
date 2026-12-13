from sys import stdin
lines = stdin.readlines()
target = lines[-1].lower().rstrip("\n")
for line in lines[:-1]:
    if target in line.lower():
        print(line, end="")