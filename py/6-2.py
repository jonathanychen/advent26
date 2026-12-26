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

def solve() -> tuple[int, int]:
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

        if node == 1:
            return check_node_1_pos(i, j)
        elif node == 3:
            return check_node_3_pos(i, j)

        return True

    def next_coords(i, j):
        curr = i * n + j
        nxt = curr + 1
        return nxt // n, nxt % n

    # Additional conditions for checking the validity of nodes 1, 2, and 3. This allows
    # us to keep the existing backtracking algorithm.
    # 
    # We know node 2 must be placed first since we are going top-left to bottom-right,
    # so we can limit the checks to that order (when placing node 1 only check node 2,
    # when placing node 3 check both node 1 and 2)
    NODE_1 = (47, 30)
    NODE_2 = (29, 59)
    NODE_3 = (56, 35)

    def check_node_1_pos(i, j):
        n2_i_diff = NODE_1[0] - NODE_2[0]
        n2_j_diff = NODE_1[1] - NODE_2[1]
        n2_i = i - n2_i_diff
        n2_j = j - n2_j_diff

        if not inbounds(n2_i, n2_j):
            return False

        if grid[n2_i][n2_j] != 2:
            return False

        return True

    def check_node_3_pos(i, j):
        n2_i_diff = NODE_3[0] - NODE_2[0]
        n2_j_diff = NODE_3[1] - NODE_2[1]
        n2_i = i - n2_i_diff
        n2_j = j - n2_j_diff

        if not inbounds(n2_i, n2_j):
            return False

        if grid[n2_i][n2_j] != 2:
            return False

        n1_i_diff = NODE_3[0] - NODE_1[0]
        n1_j_diff = NODE_3[1] - NODE_1[1]
        n1_i = i - n1_i_diff
        n1_j = j - n1_j_diff

        if not inbounds(n1_i, n1_j):
            return False

        if grid[n1_i][n1_j] != 1:
            return False

        return True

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

    node_1_coords = (-1, -1)
    node_2026_coords = (-1, -1)
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                node_1_coords = (i, j)
            if grid[i][j] == 2026:
                node_2026_coords = (i, j)

    return (
        NODE_1[0] + node_2026_coords[0] - node_1_coords[0],
        NODE_1[1] + node_2026_coords[1] - node_1_coords[1]
    )

if __name__ == "__main__":
    sys.setrecursionlimit(5000)
    print(solve())

