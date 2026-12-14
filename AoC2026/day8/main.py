from icecream import ic

file = [l.split(": ") for l in open("task.txt").read().splitlines()]
seed, start, length = file[0][1], int(file[1][1]), int(file[2][1])


def part1(seed, start, length):
    N = 0
    while True:
        N += 1
        add = seed[N - 1 : N - 1 + N]
        seed += add[::-1]

        if len(seed) > start + length:
            return seed[start - 1 : start - 1 + length]


ic("Part 1:", part1(seed, start, length))
