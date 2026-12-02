from collections import Counter

from icecream import ic

programm = open("task.txt").read().split()[0]


def distance(s, d):
    wp = "roygbvroygbv"
    c = wp.index(s)
    return wp[c + 1 :].index(d) + 1


def part1(pg):
    steps = 0
    pos = "r"

    for wp in pg:
        steps += distance(pos, wp)
        pos = wp

    return steps


def part2(pg):
    pos = "r"
    steps = 0
    programm = dict(Counter(pg))

    for _ in range(len(pg)):
        next_wps = [(distance(pos, k), k) for k, v in programm.items() if v > 0]
        dist, wp = max(next_wps)
        steps += dist
        programm[wp] -= 1
        pos = wp

    return steps


ic("Part 1:", part1(programm))
ic("Part 2:", part2(programm))
