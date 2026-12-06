from icecream import ic

coords = set()
file = open("task.txt").read().splitlines()
for r, row in enumerate(file):
    for c, char in enumerate(row):
        if char == "#":
            coords.add((r, c))


def part1():
    size = len(file)
    squares = set()
    for r in range(size - 1):
        for c in range(size - 1):
            offset = size - max(r, c)
            for o in range(1, offset):
                tl = (r, c) in coords
                tr = (r, c + o) in coords
                bl = (r + o, c) in coords
                br = (r + o, c + o) in coords
                if tl and tr and bl and br:
                    squares.add((r, c, r + o, c + o))
    return len(squares)


def part2():
    size = len(file)
    squares = set()
    for r, c in coords:
        for o in range(1, size):
            for oo in range(size):
                p1 = (r + o, c + oo)
                p2 = (r + o - oo, c + oo + o)
                p3 = (r - oo, c + o)
                if p1 in coords and p2 in coords and p3 in coords:
                    squares.add(((r, c), p1, p2, p3))
    return len(squares)


ic("Part 1:", part1())
ic("Part 2:", part2())
