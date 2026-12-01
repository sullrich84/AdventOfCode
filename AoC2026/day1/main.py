from collections import defaultdict
from functools import reduce

from icecream import ic

file = open("sample.txt").read().splitlines()
counts = defaultdict(int)
for line in file:
    counts[int(line)] += 1


def solve(fn):
    ans = []
    vs = [(v, k) for k, v in counts.items()]
    for _ in range(3):
        lm = fn(vs)
        vs.remove(lm)
        ans.append(lm[1])

    return reduce(lambda a, b: a * b, ans)


ic("Part 1:", solve(max))
ic("Part 2:", solve(min))
