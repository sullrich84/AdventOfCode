from icecream import ic

file = open("sample.txt").read().splitlines()


def part1():
    return file


ic("Part 1:", part1())
