from collections import defaultdict, deque

from icecream import ic

file = [l.replace("-", ",").split(",") for l in open("task.txt").read().splitlines()]
nodes = defaultdict(set[int])
for s, *dd in file:
    for d in dd:
        nodes[s].add(d)
        nodes[d].add(s)


def part1():
    grid = {n: set(adj) for n, adj in nodes.items()}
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


def spath(src, dest):
    queue, seen = deque([(0, [src])]), {src}
    while queue:
        steps, path = queue.popleft()
        cur = path[-1]
        if cur == dest:
            return path
        for adj in nodes[cur]:
            if adj not in seen:
                seen.add(adj)
                queue.append((steps + 1, [*path, adj]))


def find_coord(node, grid):
    for r, line in enumerate(grid):
        for c, n in enumerate(line):
            if n == node:
                return (r, c)


def part2():
    a, b, c, d = [n for n, a in nodes.items() if len(a) == 2]
    corner_pairs = [(a, b), (a, c), (a, d), (b, c), (b, d)]
    corner_paths = [spath(a, b) for a, b in corner_pairs]

    edge_len = min(map(len, corner_paths))
    edge_paths = [cp for cp in corner_paths if len(cp) == edge_len]

    for top_row in [*edge_paths, *[list(reversed(r)) for r in edge_paths]]:
        grid = [[0] * edge_len for _ in range(edge_len)]
        known = set(top_row)

        # Replace top row with path from edge to edge
        grid[0] = top_row

        for r in range(1, edge_len):
            for c in range(edge_len):
                top_node = grid[r - 1][c]
                adj = [n for n in nodes[top_node] if n not in known]
                grid[r][c] = adj[0]
                known.add(adj[0])

        c1 = find_coord("1", grid)
        c2 = find_coord("2", grid)
        c3 = find_coord("3", grid)
        ct = find_coord("2026", grid)

        c1d = (47, 30)
        c2d = (29, 59)
        c3d = (56, 35)

        row_offset = set([c1d[0] - c1[0], c2d[0] - c2[0], c3d[0] - c3[0]])
        col_offset = set([c1d[1] - c1[1], c2d[1] - c2[1], c3d[1] - c3[1]])

        if len(row_offset) == 1 and len(col_offset) == 1:
            return f"{ct[0] + [*row_offset][0]},{ct[1] + [*col_offset][0]}"


ic("Part 1:", part1())
ic("Part 2:", part2())
