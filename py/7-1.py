import sys

def parse_input(filename: str) -> tuple[
    dict[str, tuple[int,int]], 
    dict[str, tuple[str,int,int]], 
    dict[str, tuple[str,str]]
]:
    locs = {}
    rel_locs = {}
    btwn_locs = {}

    with open(filename, 'r') as f:
        for line in f.readlines():
            tokens = line.split()
            if len(tokens) == 0:
                continue

            id_, _, rule = tokens[:3]
            if rule == "at":
                x, y = tokens[3].split(",")
                locs[id_] = (int(x), int(y))
            elif rule == "between":
                a, b = tokens[3], tokens[5]
                btwn_locs[id_] = (a, b)
            else:
                dx, dy = rule.split(",")
                rel_locs[id_] = (tokens[4], int(dx), int(dy))

    return locs, rel_locs, btwn_locs

def solve() -> tuple[int, int]:
    locs, rels, btwns = parse_input("../inputs/7.txt")

    def lookup(loc_id: str) -> tuple[int, int]:
        if loc_id in locs:
            return locs[loc_id]
        elif loc_id in rels:
            rel_id, rel_dx, rel_dy = rels[loc_id]
            rel_x, rel_y = lookup(rel_id)
            return rel_x + rel_dx, rel_y + rel_dy
        elif loc_id in btwns:
            p1_id, p2_id = btwns[loc_id]
            p1_x, p1_y = lookup(p1_id)
            p2_x, p2_y = lookup(p2_id)
            return (p1_x + p2_x) // 2, (p1_y + p2_y) // 2

        raise ValueError("something wacky here")

    return lookup("SHOVEL") 

if __name__ == "__main__":
    sys.setrecursionlimit(5000)
    print(solve())

