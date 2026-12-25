with open("./data/day3/day3.txt") as f:
    input = []
    for l in f.readlines():
        input.append([c for c in l][:-1])


def count_squares(row, col, input):
    widths = []
    for i in range(col, len(input[row])):
        if input[row][i] == "#" and i > col:
            widths.append(i - col)

    res = 0
    for w in widths:
        try:
            tl = input[row][col]
            tr = input[row][col + w]
            bl = input[row + w][col]
            br = input[row + w][col + w]
            if tl == "#" and tr == "#" and bl == "#" and br == "#":
                res += 1
        except:
            continue

    return res


def part1():
    res = 0
    for row in range(len(input)):
        for col in range(len(input[row])):
            if input[row][col] == "#":
                res += count_squares(row, col, input)

    return res


def part2():
    trees = set()
    for row in range(len(input)):
        for col in range(len(input[row])):
            if input[row][col] == "#":
                trees.add((row, col))

    res = 0
    for tl0, tl1 in trees:
        for tr0, tr1 in trees:
            # Vector
            v0, v1 = tr0 - tl0, tr1 - tl1

            # Only count each square once (also skips the same tree)
            if not (v1 > 0 and v0 >= 0):
                continue

            # Vector rotated 90 degrees
            r0, r1 = v1, -v0

            # Bottom right
            br0, br1 = tr0 + r0, tr1 + r1

            # Bottom left
            bl0, bl1 = tl0 + r0, tl1 + r1

            if (br0, br1) in trees and (bl0, bl1) in trees:
                res += 1

    return res


# print(part1())
print(part2())
