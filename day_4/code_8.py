import os, time
from code_7 import min_instructions

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input_7_8.txt")
with open(path) as f:
    giant = "".join(line.strip() for line in f)

print("Length:", len(giant))
t = time.time()
print("Part Two:", min_instructions(giant), f"({time.time()-t:.1f}s)")