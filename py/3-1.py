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

    for side in range(1, min(m, n)):
        for i in range(m - side):
            for j in range(n - side):
                top_left = grid[i][j] == "#"
                top_right = grid[i][j+side] == "#"
                bottom_left = grid[i+side][j] == "#"
                bottom_right = grid[i+side][j+side] == "#"
                if (
                    top_left and
                    top_right and
                    bottom_left and 
                    bottom_right
                ):
                    count += 1

    return count

if __name__ == "__main__":
    print(solve())

