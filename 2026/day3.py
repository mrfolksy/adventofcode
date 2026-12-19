with open("./data/day3/day3.test.3.1.txt") as f:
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


print(part1())
