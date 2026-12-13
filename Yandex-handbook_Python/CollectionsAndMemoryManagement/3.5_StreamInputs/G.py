file = input()
with open(file, mode="r", encoding="UTF-8") as nums:
    numbers = []
    for line in nums.readlines():
        numbers += [int(i) for i in line.rstrip("\n").split()]
    print(len(numbers))
    print(sum([1 for i in numbers if i > 0]))
    print(min(numbers))
    print(max(numbers))
    print(sum(numbers))
    print(round((sum(numbers) / len(numbers)), 2))