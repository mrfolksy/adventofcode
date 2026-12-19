

with open("./data/day2.txt") as f:
    input = f.readlines()[0]

map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def distance(curr, next):
    if curr == next:
        return 6
    if map[curr] > map[next]:
        return (6 + (map[next] - map[curr]))
    else:
        return (map[next] - map[curr])


def part1(input):
    instr = [c for c in input][:-1]

    curr, acc = "r", 0
    for next in instr:
        acc += distance(curr, next)
        curr = next
    return acc

def part2(input):
    instr = ["r"] + [c for c in input][:-1]

    for i in range(len(instr)):
        curr = instr[i]
        max = (-1, "", -1) 
        for j in range(i+1, len(instr)):
            next = instr[j]
            mov = distance(curr, next)
            if mov > max[0]:
                max = (mov, next, j)
            # print(f"[curr: {curr}, next: {next}, mov {mov}, i: {i}, j: {j}]")

        if max[2] != -1:
            instr[i+1], instr[max[2]] = instr[max[2]], instr[i+1]

        # print("---------")
 
    instr.append("\n")
    return part1("".join(instr[1:]))
            
      
# input = "vrvbvg\n"
print(f"Part1: {part1(input)}")
print(f"Part2: {part2(input)}")

