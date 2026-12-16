import argparse
from pathlib import Path

def add_seq(in_str, seq_to_add = "roygbv"):
    out_str = in_str + seq_to_add
    return out_str


parser = argparse.ArgumentParser(description="move along a repeating sequence")
parser.add_argument("filename", help="Path to the robot's program file")
args = parser.parse_args()

program = Path(args.filename).read_text(encoding="utf-8").strip()

print(f"Program: {program}")


waypoints = ""
seq = "roygbv"

pos = 0
dist_traveled = 0

# ** START HERE

for n in program:

    print(f"\nWP = {waypoints}")
    print(f"Next WP: {n}")
    # Make sure there are enough spots in the repeating waypoints
    while len(waypoints) < len(seq) + 1:
        waypoints = add_seq(waypoints)
        print(f"WP* = {waypoints}")

    # set the current position to "^" to eliminate it from "find" contention
    waypoints = "^" + waypoints[1:]

    # find the location of waypoint n
    next_dist = waypoints.find(n)
    print(f"Dist to next waypoint '{n}' = {next_dist}")
    pos += next_dist
    dist_traveled += abs(next_dist)
    print(f"Pos = {pos}, Dist = {dist_traveled}")

    waypoints = waypoints[next_dist:]

