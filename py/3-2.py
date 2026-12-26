def parse_input(filename: str) -> list[list[str]]:
    data: list[list[str]] = [] 
    with open(filename, 'r') as f:
        for line in f.readlines():
            cleaned = line.strip()
            if cleaned:
                data.append(list(cleaned))
    return data

def solve() -> int:
    grid: list[list[str]] = parse_input("../inputs/3.txt")
    count: int = 0

    m, n = len(grid), len(grid[0])

    def inbounds(ci: int, cj: int):
        return 0 <= ci < m and 0 <= cj < n

    for tl_i in range(m):
        for tl_j in range(n):
            if grid[tl_i][tl_j] == "#":
                for di in range(m - tl_i):
                    for dj in range(1, n - tl_j):
                        tr_i, tr_j = di + tl_i, dj + tl_j
                        bl_i, bl_j = dj + tl_i, -di + tl_j
                        br_i, br_j = dj + di + tl_i, -di + dj + tl_j
                        if (
                            inbounds(tr_i, tr_j) and grid[tr_i][tr_j] == "#" and
                            inbounds(bl_i, bl_j) and grid[bl_i][bl_j] == "#" and
                            inbounds(br_i, br_j) and grid[br_i][br_j] == "#"
                        ):
                            count += 1

    return count

if __name__ == "__main__":
    print(solve())

