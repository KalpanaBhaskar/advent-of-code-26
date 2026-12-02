colors = "roygbv"
color_index = {c: i for i, c in enumerate(colors)}

with open("input_3_4.txt", "r") as f:
    program = f.read().strip()

pos = 0  # start at red (index 0)
total = 0

for instruction in program:
    target = color_index[instruction]
    current_color = pos % 6
    steps = (target - current_color) % 6
    if steps == 0:
        steps = 6  # same color = travel full cycle to next instance
    total += steps
    pos += steps

print("Total distance:", total)