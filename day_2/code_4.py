from collections import Counter

colors = "roygbv"
color_index = {c: i for i, c in enumerate(colors)}

with open("input_3_4.txt", "r") as f:
    program = f.read().strip()

# Count available instructions
available = Counter(program)

pos = 0
total = 0

for _ in range(len(program)):
    current_color = pos % 6
    
    # Find the instruction that gives the maximum distance
    best_instruction = None
    best_distance = 0
    
    for c in available:
        if available[c] > 0:
            target = color_index[c]
            steps = (target - current_color) % 6
            if steps == 0:
                steps = 6
            if steps > best_distance:
                best_distance = steps
                best_instruction = c
    
    # Use the best instruction
    available[best_instruction] -= 1
    if available[best_instruction] == 0:
        del available[best_instruction]
    
    total += best_distance
    pos += best_distance

print("Total distance:", total)