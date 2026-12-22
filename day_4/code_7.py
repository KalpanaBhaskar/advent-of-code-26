import os

FILENAME = "input_7_8.txt"
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), FILENAME)

def min_instructions(barcode):
    """Smallest k such that a length-k pattern, repeated, matches every known color."""
    n = len(barcode)
    for k in range(1, n + 1):
        pattern = [None] * k
        ok = True
        for i, ch in enumerate(barcode):
            if ch == '?':
                continue
            slot = i % k
            if pattern[slot] is None:
                pattern[slot] = ch
            elif pattern[slot] != ch:
                ok = False
                break
        if ok:
            return k
    return n

with open(path) as f:
    barcodes = [line.strip() for line in f if line.strip()]

total = sum(min_instructions(b) for b in barcodes)
print("Total instructions:", total)