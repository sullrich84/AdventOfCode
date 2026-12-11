import itertools
from collections import deque

from icecream import ic

buttons = [l[1:-1] for l in open("task.txt").read().splitlines()[0].split(" ")]


def compute(btn, val="0"):
    if "*" in btn:
        return str(int(val) * int(btn[1:]))
    elif "/" in btn:
        return str(int(val) // int(btn[1:]))
    elif "->" in btn:
        s, d = btn.split("->")
        return val.replace(s, d)
    elif "oct" == btn:
        return str(oct(int(val))[2:])
    elif "bksp" == btn:
        return val[:-1] if len(val) > 1 else "0"
    else:
        return btn if val == "0" else val + btn


def part1():
    values = set()
    for n in range(1, 4):
        for btns in list(itertools.product(buttons, repeat=n)):
            val = "0"
            for btn in btns:
                val = compute(btn, val)
            values.add(val)
    return sum(map(int, values))


def part2():
    Q = deque([("0", btn) for btn in buttons])
    solved, results = set(), set()

    while Q:
        val, btn = Q.pop()

        solved.add((val, btn))
        nval = compute(btn, val)
        nval = nval if len(nval) <= 4 else val
        results.add(int(nval))

        for nbtn in buttons:
            if (nval, nbtn) not in solved:
                Q.append((nval, nbtn))

    return sum(results)


ic("Part 1:", part1())
ic("Part 2:", part2())
