import sys

def count_squares(grid):
    """Count axis-aligned squares whose four corners are all trees ('#')."""
    rows = len(grid)
    # Column indices of trees in each row, sorted left to right.
    tree_cols = [[c for c, ch in enumerate(row) if ch == '#'] for row in grid]
    # All tree coordinates, for O(1) corner lookups.
    tree_set = {(r, c) for r in range(rows) for c in tree_cols[r]}

    count = 0
    for r1 in range(rows):
        cols = tree_cols[r1]
        for i, c1 in enumerate(cols):          # top-left corner
            for c2 in cols[i + 1:]:            # top-right corner, same row
                d = c2 - c1                    # side length
                r2 = r1 + d                    # bottom row
                if r2 < rows and (r2, c1) in tree_set and (r2, c2) in tree_set:
                    count += 1
    return count

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input_5_6.txt"
    with open(path) as f:
        grid = [line.strip() for line in f if line.strip()]
    print(count_squares(grid))

# run using  : python3 code_5.py input_5_6.txt 