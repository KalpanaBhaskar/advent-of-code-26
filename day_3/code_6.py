import os

# Read the input file from the same folder as this script
FILENAME = "input_5_6.txt"
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), FILENAME)

with open(path) as f:
    grid = [line.strip() for line in f if line.strip()]


def count_axis_aligned(grid):
    """Part One: squares with sides parallel to the grid."""
    rows = len(grid)
    tree_cols = [[c for c, ch in enumerate(row) if ch == '#'] for row in grid]
    tree_set = {(r, c) for r in range(rows) for c in tree_cols[r]}

    count = 0
    for r1 in range(rows):
        cols = tree_cols[r1]
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                d = c2 - c1
                r2 = r1 + d
                if r2 < rows and (r2, c1) in tree_set and (r2, c2) in tree_set:
                    count += 1
    return count


def count_rotated(grid):
    """Part Two: squares at any rotation, found via their diagonals."""
    trees = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '#']
    tree_set = set(trees)

    hits = 0
    n = len(trees)
    for i in range(n):
        ar, ac = trees[i]
        for j in range(i + 1, n):
            dr, dc = trees[j][0] - ar, trees[j][1] - ac
            if (dr + dc) % 2:
                continue
            x = (dr + dc) // 2
            y = (dc - dr) // 2
            c = (ar + x, ac + y)
            d = (ar - y, ac + x)
            if c in tree_set and d in tree_set:
                hits += 1
    return hits // 2


print("Part One (axis-aligned):", count_axis_aligned(grid))
print("Part Two (rotated):     ", count_rotated(grid))