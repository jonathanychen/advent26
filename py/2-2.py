from collections import Counter

def parse_input(filename: str) -> str:
    data: str
    with open(filename, 'r') as f:
        data = f.readline().strip()
    return data

def solve() -> int:
    ops = parse_input("../inputs/2.txt")
    counts = Counter(ops)
    
    new_ops = ""
    for c in "rvbgyo":
        new_ops += c * counts[c]

    dist = 0

    positions = {
        c: i for i, c in enumerate("roygbv")
    }

    prev = "r"
    for op in new_ops:
        nxt = positions[op]
        if nxt <= positions[prev]:
            dist += (6 + nxt) - positions[prev]
        else:
            dist += nxt - positions[prev]
        prev = op

    return dist

if __name__ == "__main__":
    print(solve())

