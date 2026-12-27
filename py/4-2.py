from collections import defaultdict
from functools import reduce

def parse_input(filename: str) -> str:
    data: str = "" 
    with open(filename, 'r') as f:
        for line in f.readlines():
            data += line.strip()
    return data

"""
Fun problem! overall idea is to find all indices of required characters,
and then try increasingly longer sequences of instructions to see if any 
relative positions overlap. 
"""
def solve() -> int:
    barcode: str = parse_input("../inputs/4.txt")
    count: int = 0

    cleaned = barcode.strip("?")
    if cleaned == "":
        return 1

    indices = defaultdict(list)
    for i, c in enumerate(cleaned):
        if c != "?":
            indices[c].append(i)

    unique_chars = len(indices)

    for seq_len in range(unique_chars, len(cleaned) + 1):
        relative_pos = {
            c: set([i % seq_len for i in inds]) for c, inds in indices.items()
        }

        count_relative_pos = sum([len(rel_pos) for rel_pos in relative_pos.values()])
        joined_relative_pos = reduce(lambda acc, elem: acc | elem, relative_pos.values(), set())

        valid_sequence = len(joined_relative_pos) == count_relative_pos 
        if valid_sequence:
            count += seq_len
            break

    return count

if __name__ == "__main__":
    print(solve())

