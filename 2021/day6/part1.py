from collections import Counter

with open("input.txt", "r") as f:
  nums = list(map(int, f.read().strip().split(',')))
  
  counts = Counter(nums)
  days = 256

  for _ in range(days):
    zero = counts[0]

    for t in range(8):
      counts[t] = counts[t + 1]
    counts[8] = zero
    counts[6] += zero
  
  print(sum(counts.values()))