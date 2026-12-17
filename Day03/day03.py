import argparse
from pathlib import Path
from itertools import combinations

def parse(filename: str) -> set:
    trees = set()
    with open(filename) as f:
        trees = {
            (r, c)
            for r, line in enumerate(f)
            for c, char in enumerate(line.strip())
            if char == "#"
        }
    return trees


def part1(trees: set) -> int:
    unique_squares = set()
    for a, b in combinations(sorted(trees),2):
        # Are they on the same row?
        if a[0] == b[0]:
            # find side length (s)
            s = b[1] - a[1]

            # calculate what points c and d should be
            c = (a[0] + s, a[1])
            d = (a[0] + s, a[1] + s)

            #print(f"[{a},{b},{c},{d}]")
            # is c (r+s, c) a tree?
            # is d (r+s, c+s) a tree?
            if c in trees and d in trees:
                #We have a tree!
                square = tuple(sorted([a,b,c,d]))
                #print("TREE! -->", square)
                unique_squares.add(square)

    return len(unique_squares)

def part2(trees: set) -> int:
    unique_squares = set()
    for a,b in combinations(sorted(trees),2):
        #get the vector between the two points
        vector = ( (b[0] - a[0]), (b[1] - a[1]) )

        # rotate the vector 90º clockwise
        rot_cw = (vector[1], -1*vector[0])

        c = ( a[0] + rot_cw[0], a[1] + rot_cw[1])
        d = ( b[0] + rot_cw[0], b[1] + rot_cw[1])

        if c in trees and d in trees:
            #We have a tree!
            square = tuple(sorted([a,b,c,d]))
            unique_squares.add(square)
    return len(unique_squares)

def main():
    parser = argparse.ArgumentParser(
        description="Tree Mapping")
    parser.add_argument(
        "filename",
        nargs="?",
        default="input.txt",
        help="Path to the file to read" )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true")
    args = parser.parse_args()

    trees = parse(args.filename)

    print("Part 1:", part1(trees))
    print("Part 2:", part2(trees))

if __name__ == "__main__":
    main()
