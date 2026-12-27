from math import isqrt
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

    return seed, start + 100000000000000, length

"""
Disclaimer: definitely needed help to understand and implement this.

The important thing to see is that the character at any given index can be 
traced back to the exact character that it matches in the seed. Knowing this,
we can write a resolver function that uses the string construction pattern to
lookup each character we need for the password.
"""
def solve() -> str:
    seed, start, length = parse_input("../inputs/8.txt")

    def find_step(i: int) -> int:
        k = i - len(seed)
        return (isqrt(1 + 8*k) - 1) // 2 + 1

    def source_index(i: int, step: int) -> int:
        start = len(seed) + step * (step - 1) // 2
        offset = i - start
        return 2 * (step - 1) - offset

    def resolve(i: int) -> str:
        if i < len(seed):
            return seed[i]

        step = find_step(i)
        source = source_index(i, step)

        return resolve(source)

    result = [
        resolve(i) for i in range(start - 1, start - 1 + length)
    ]

    return "".join(result)

if __name__ == "__main__":
    sys.setrecursionlimit(5000)
    print(solve())

