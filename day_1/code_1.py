from collections import Counter

with open('input_1.txt', 'r') as f:
    nums = [int(line.strip()) for line in f if line.strip()]

print(f"Total numbers: {len(nums)}")

counts = Counter(nums)
top3 = counts.most_common(3)
print("Top 3:", top3)

result = top3[0][0] * top3[1][0] * top3[2][0]
print("Answer:", result)