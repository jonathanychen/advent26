from collections import defaultdict
import math
import sys

def parse_input(filename: str) -> dict[int, set[int]]:
    data: dict[int, set[int]] = defaultdict(set)
    with open(filename, 'r') as f:
        for line in f.readlines():
            cleaned = line.strip()
            src, conns = cleaned.split("-")
            for conn in conns.split(","):
                data[int(src)].add(int(conn))
                data[int(conn)].add(int(src))

    return data

def solve() -> int:
    graph = parse_input("../inputs/6.txt")

    n = int(math.sqrt(len(graph)))

    types = {
        "corner": set(),
        "edge": set(),
        "inner": set() 
    }

    for node, conns in graph.items():
        if len(conns) == 2:
            types["corner"].add(node)
        elif len(conns) == 3:
            types["edge"].add(node)
        elif len(conns) == 4:
            types["inner"].add(node)

    grid = [[-1] * n for _ in range(n)]

    def iscorner(i, j):
        return (
            (i == 0 and j == 0) or
            (i == 0 and j == n - 1) or 
            (i == n - 1 and j == 0) or 
            (i == n - 1 and j == n - 1)
        )

    def isedge(i, j):
        return i == 0 or i == n - 1 or j == 0 or j == n - 1

    def inbounds(i, j):
        return 0 <= i < n and 0 <= j < n

    def valid_candidate(i, j, node):
        if inbounds(i - 1, j) and node not in graph[grid[i-1][j]]:
            return False
        if inbounds(i, j - 1) and node not in graph[grid[i][j-1]]:
            return False

        return True

    def next_coords(i, j):
        curr = i * n + j
        nxt = curr + 1
        return nxt // n, nxt % n

    def backtrack(i, j, remaining):
        # Base completion case
        if i == n and j == 0:
            return True

        if iscorner(i, j):
            candidates = remaining["corner"]
            for nxt in candidates:
                if valid_candidate(i, j, nxt):
                    grid[i][j] = nxt
                    remaining["corner"].remove(nxt)
                    ni, nj = next_coords(i, j)
                    result = backtrack(ni, nj, remaining)
                    if result:
                        return True 
                    remaining["corner"].add(nxt)
                    grid[i][j] = -1
        elif isedge(i, j):
            candidates = remaining["edge"]
            for nxt in candidates:
                if valid_candidate(i, j, nxt):
                    grid[i][j] = nxt
                    remaining["edge"].remove(nxt)
                    ni, nj = next_coords(i, j)
                    result = backtrack(ni, nj, remaining)
                    if result:
                        return True 
                    remaining["edge"].add(nxt)
                    grid[i][j] = -1
        else:
            candidates = remaining["inner"]
            for nxt in candidates:
                if valid_candidate(i, j, nxt):
                    grid[i][j] = nxt
                    remaining["inner"].remove(nxt)
                    ni, nj = next_coords(i, j)
                    result = backtrack(ni, nj, remaining)
                    if result:
                        return True 
                    remaining["inner"].add(nxt)
                    grid[i][j] = -1

        return False

    backtrack(0, 0, types)

    return grid[n // 2][n // 2]

if __name__ == "__main__":
    sys.setrecursionlimit(5000)
    print(solve())

