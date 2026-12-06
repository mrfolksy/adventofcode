from collections import Counter
from math import prod

with open("./data/day1.txt") as f:
    data = f.readlines()


def part1():
    counts = Counter(int(x) for x in data)
    return prod(elem for elem, _ in  counts.most_common(3))

def part2():
    counts = Counter(int(x) for x in data)
    return prod(elem for elem, _ in counts.most_common()[-3:])

print(f"Part 1: code is {part1()}")
print(f"Part 1: code is {part2()}")

