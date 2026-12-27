from collections import defaultdict
from fractions import Fraction
from typing import Optional

type Numeric = int | Fraction
type Coords = tuple[Numeric, Numeric]
type Coeffs = dict[str, Numeric]
type Equation = tuple[Coeffs, Coords]

"""
Model input as system of linear equations, to allow us to perform Gaussian elimiation. 
This allows us to deduce information in the _reverse_ of the defined rules, since each rule
represents a constraint on the system. Part 1 only required us to look from left to right 
for each rule, part 2 requires a more complete look at the system to solve for X's position.
"""
def parse_input(filename: str) -> list[Equation]:
    equations = []

    with open(filename, 'r') as f:
        for line in f.readlines():
            tokens = line.split()
            if len(tokens) == 0:
                continue

            id_, _, rule = tokens[:3]
            
            coeffs = defaultdict(int)
            x, y = 0, 0

            if rule == "at":
                coeffs[id_] = 1
                pos = tokens[3].split(",")
                x, y = int(pos[0]), int(pos[1])
            elif rule == "between":
                a, b = tokens[3], tokens[5]
                coeffs[id_] = 2
                coeffs[a] = -1
                coeffs[b] = -1
            else:
                other_id = tokens[4]
                coeffs[id_] = 1
                coeffs[other_id] = -1
                rel = tokens[2].split(",")
                x, y = int(rel[0]), int(rel[1])

            entry = coeffs, (x, y)
            equations.append(entry)

    return equations

def solve() -> Optional[Coords]:
    target = "X"
    equations = parse_input("../inputs/7.txt")
    pivots = {}


    # We choose pivot variables in alphabetical order, saving the target for last.
    # This ensures that once we reach the target, assuming the system is solvable for it,
    # then we are able to calculate it directly.
    def choose_variable(coeffs: Coeffs) -> str:
        return min(coeffs, key=lambda v: (v == target, v))

    # Gaussian elimination step. Given a:
    # - row: equation
    # - pivot: equation
    # - var: chosen variable to eliminate
    # Utilizes the pivot equation to eliminate the variable from the row equation,
    # giving us a new row to try solving for our target with.
    def eliminate(row: Equation, pivot: Equation, var: str) -> Equation:
        coeffs, (x, y) = row
        p_coeffs, (p_x, p_y) = pivot 

        factor = coeffs[var]

        for var, coeff in p_coeffs.items():
            coeffs[var] = coeffs.get(var, 0) - factor * coeff
            
            if coeffs[var] == 0:
                del coeffs[var]

        return coeffs, (x - factor * p_x, y - factor * p_y)

    # Normalize some equation against a variable, so that the coefficient
    # of that variable = 1. Makes it easier to utilize pivots since it sets the 
    # corresponding variable to 1, and eventually gives us our answer as well. 
    def normalize(row: Equation, var: str) -> Equation:
        coeffs, (x, y) = row
        divisor = coeffs[var]

        return (
            {k: Fraction(v, divisor) for k, v in coeffs.items()},
            (Fraction(x, divisor), Fraction(y, divisor))
        )

    # Main Gaussian elimination loop. Iterate through equations, and for each one,
    # while there are coefficients to eliminate, repeatedly choose a variable to eliminate 
    # if a pivot is available and allows us to do so. 
    for row in equations:
        while row[0]:
            variable = choose_variable(row[0])

            if variable in pivots:
                row = eliminate(row, pivots[variable], variable)
            else:
                pivots[variable] = normalize(row, variable)
                break

    return pivots[target][1]

if __name__ == "__main__":
    print(solve())

