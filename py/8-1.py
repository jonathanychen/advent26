import sys

def parse_input(filename: str) -> tuple[
    str, int, int
]:
    seed = ""
    start = 0
    length = 0
    with open(filename, 'r') as f:
        for i, line in enumerate(f.readlines()):
            try:
                tokens = line.strip().split()
                if i == 0:
                    seed = tokens[1] 
                elif i == 1:
                    start = int(tokens[2])
                elif i == 2:
                    length = int(tokens[2])
            except:
                continue

    return seed, start, length

def solve() -> str:
    seed, start, length = parse_input("../inputs/8.txt")
    print(seed, start, length)

    curr = seed 
    i = 1
    while len(curr) < start + length:
        slice_start = i - 1
        slice = curr[slice_start : slice_start + i]

        curr = curr + slice[::-1]
        i += 1

    return curr[start - 1 : start - 1 + length]

if __name__ == "__main__":
    sys.setrecursionlimit(5000)
    print(solve())

