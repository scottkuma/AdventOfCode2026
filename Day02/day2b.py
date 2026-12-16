import argparse
from pathlib import Path
from collections import Counter

def fill_out_waypoints(in_str, seq_to_add = "roygbv"):
    out_str = in_str
    while len(out_str) < len(seq_to_add) + 1:
        out_str = out_str + seq_to_add
    return out_str



parser = argparse.ArgumentParser(description="move along a repeating sequence")
parser.add_argument("filename", help="Path to the robot's program file")
args = parser.parse_args()

program = Path(args.filename).read_text(encoding="utf-8").strip()
program = list(program)

program_as_executed = []

print(f"Program: {program}")


waypoints = ""
seq = "roygbv"

pos = 0
dist_traveled = 0


# ** START HERE **

while len(program) > 0:

    # Make sure there are enough spots in the repeating waypoints
    waypoints = fill_out_waypoints(waypoints,"roygbv")

    # set the current position (Position 0) to "^" to eliminate it from "find" contention
    # equivalent of ^ plus slice from position 1 onward
    curr_waypoint = str(waypoints[0])
    waypoints = "^" + waypoints[1:]

    # Print current situation
    print(f"\nCurrently on {curr_waypoint}")
    print(f"Next WPs on track = {waypoints}")

    # Get counts of remaining program colors:
    counts = Counter(program)

    max_dist = 0
    max_color = ""
    print("Getting Distances:")
    for c in counts:
        dist_to_c = waypoints.find(c)
        print("  ",c, dist_to_c)
        if dist_to_c  > max_dist:
            max_dist = dist_to_c
            max_color = c

    print(f"Max is {max_color} at dist {max_dist}")
    pos += max_dist
    dist_traveled += abs(max_dist)
    program_as_executed.append(program.pop(program.index(max_color)))

    print(f"Program As Executed: {"".join(program_as_executed)}")
    print(f"Remaining Program: {program}\n\n")

    # drop waypoints before current location
    waypoints = waypoints[max_dist:]

print("\n\n\n","*" * 10,"\n\n")

print(f"Program as Executed: {"".join(program_as_executed)}")
print(f"Final Distance: {dist_traveled}")

