from collections import Counter

def parse_input(filename: str) -> list[int]:
    data: list[int] = []
    with open(filename, 'r') as f:
        for line in f.readlines():
            try:
                data.append(int(line))
            except ValueError:
                print(f"Could not convert line: {line}")
    return data

def solve() -> int:
    all_ids = parse_input("../inputs/1-1.txt")

    counter = Counter() 
    for _id in all_ids:
        counter[_id] += 1

    most_common = list(map(lambda x: x[0], sorted(counter.items(), key=lambda x: x[1], reverse=True)))
    first, second, third = most_common[-1], most_common[-2], most_common[-3]

    return first * second * third

if __name__ == "__main__":
    print(solve())
