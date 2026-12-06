from icecream import ic

file = open("task.txt").read().splitlines()


def costs(seq):
    for idx in range(1, len(seq) + 1):
        groups = tuple(set(seq[n::idx].replace("?", "")) for n in range(idx))
        if all(len(group) <= 1 for group in groups):
            return idx


def part1():
    return sum([costs(line) for line in file])


def part2():
    return costs("".join(file))


ic("Part 1:", part1())
ic("Part 2:", part2())
