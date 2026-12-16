import argparse
from collections import Counter
from math import prod
from pathlib import Path

def parse(text: str) -> list[int]: 
    return [int(x) for x in text.split()]

def part1(ids: list[int]) -> int: 
    c = Counter(ids)
    top3 = [value for value, _ in c.most_common(3)]
    return prod(top3)

def part2(ids: list[int]) -> int: 
    c = Counter(ids)
    bottom3 = [value for value, _ in c.most_common()[-3:]]
    return prod(bottom3)

def main():
    parser = argparse.ArgumentParser(description="find & multiply most common values (part 1) and least common values (part 2) in a list with 1 ID per line")
    parser.add_argument("filename", help="Path to the file to read")
    args = parser.parse_args()

    example_ids = parse(Path("example.txt").read_text())
    assert part1(example_ids) == 186276, "Part 1 fails on example"
    assert part2(example_ids) == 193050, "Part 2 fails on example"

    

    ids = parse(Path(args.filename).read_text())

    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))

if __name__ == "__main__":
    main()
