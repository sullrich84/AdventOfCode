from collections import defaultdict

from icecream import ic

file = [l.replace("-", ",").split(",") for l in open("sample.txt").read().splitlines()]
nodes = defaultdict(set[int])
for s, *dd in file:
    for d in dd:
        nodes[s].add(d)
        nodes[d].add(s)


def part1():
    grid = nodes.copy()
    while len(grid) > 1:
        outer = set()
        for n, adj in grid.items():
            if len(adj) in {2, 3}:
                outer.add(n)
        for n in outer:
            del grid[n]
        for n, adj in grid.items():
            adj.difference_update(outer)

    return list(grid.keys())[0]


def part2():
    grid = defaultdict(set[tuple[int]])
    grid["1"] = [(11, 20)]
    grid["2"] = [(10, 22)]
    grid["3"] = [(12, 22)]

    D = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    solved = []
    while len(solved) < len(nodes):
        solved = [n for n, adj in grid.items() if len(adj) == 1]
        for n in solved:
            x, y = grid[n][0]
            for adj in nodes[n]:
                for dx, dy in D:
                    grid[adj].add((0, 0))

        break

    ic(grid)


# ic("Part 1:", part1())
ic("Part 2:", part2())
