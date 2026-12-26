from typing import Callable
import sys

def init_append(value: int) -> Callable:
    def append(curr: int) -> int:
        return curr * 10 + value

    return append

def init_multiply(value: int) -> Callable:
    def multiply(curr: int) -> int:
        return curr * value

    return multiply

def init_divide(value: int) -> Callable:
    def divide(curr: int) -> int:
        return curr // value

    return divide

def init_replace(a: int, b: int) -> Callable:
    def replace(curr: int) -> int:
        curr_str = str(curr)
        new_str = ""
        for c in curr_str:
            if c == str(a):
                new_str += str(b)
            else:
                new_str += c
        return int(new_str)

    return replace

def init_octal() -> Callable:
    def octal(curr: int) -> int:
        return int(oct(curr)[2:])

    return octal

def init_backspace() -> Callable:
    def backspace(curr: int) -> int:
        return curr // 10

    return backspace


def parse_input(filename: str) -> list[Callable]:
    fns: list[Callable] = []
    with open(filename, 'r') as f:
        line = f.readline().strip()
        for token in line.split():
            op = token[1:-1]
            if op == "bksp":
                fns.append(init_backspace())
            elif op == "oct":
                fns.append(init_octal())
            elif op.isnumeric():
                fns.append(init_append(int(op)))
            elif op[0] == "*" and op[1:].isnumeric():
                fns.append(init_multiply(int(op[1:])))
            elif op[0] == "/" and op[1:].isnumeric():
                fns.append(init_divide(int(op[1:])))
            elif len(op) >= 4 and op[1:-1] == "->":
                fns.append(init_replace(int(op[0]), int(op[-1])))

    return fns

def solve() -> int:
    fns = parse_input("../inputs/5.txt")

    seen = set()

    def dfs(curr: int, path: list = []) -> None:
        if curr >= 10000 or curr in seen:
            return

        seen.add(curr)

        for fn in fns:
            try:
                dfs(fn(curr), path + [fn])
            except:
                pass

    dfs(0)

    return sum(seen)

if __name__ == "__main__":
    sys.setrecursionlimit(50000)
    print(solve())

