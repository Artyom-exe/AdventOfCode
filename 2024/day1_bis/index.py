left, right = [], []
with open("input.txt", "r") as f:
  for line in f:
    a, b = line.strip().split()
    left.append(int(a))
    right.append(int(b))

left.sort()
right.sort()

count = {}
for i in range(len(right)):
  count[right[i]] = 1 + count.get(right[i], 0)
total = 0
for n in left:
  if n in count:
    total += n * count[n]
print(total)

# Solution plus concise

# from collections import Counter

# right_counts = Counter(right)
# total = sum(n * right_counts[n] for n in left)
# print(total)


