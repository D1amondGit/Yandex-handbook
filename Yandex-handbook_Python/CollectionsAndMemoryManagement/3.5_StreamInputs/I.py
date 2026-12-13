first = input()
second = input()
with open(first, mode="r", encoding="UTF-8") as file:
    with open(second, mode="w", encoding="UTF-8") as answer:
        s = ""
        for line in file:
            lin = " ".join(line.replace("\t", "").rstrip("\n").split())
            if lin:
                s += f"{lin}\n"
        answer.write(s)