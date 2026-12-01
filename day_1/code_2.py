from collections import Counter

with open('input_1.txt', 'r') as f:
    nums = [int(line.strip()) for line in f if line.strip()]

counts = Counter(nums)
bottom3 = counts.most_common()[:-4:-1]  # last 3 (least common)
print("Bottom 3:", bottom3)

result = bottom3[0][0] * bottom3[1][0] * bottom3[2][0]
print("Answer:", result)