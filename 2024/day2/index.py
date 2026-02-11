count = 0
with open('input.txt', 'r') as f:
  for line in f:
    levels = list(map(int, line.strip().split()))
    diffs = [b - a for a, b in zip(levels, levels[1:])]

    increasing = all(d > 0 for d in diffs)
    decreasing = all(d < 0 for d in diffs)

    safe = (decreasing or increasing) and all(1 <= abs(d) <= 3 for d in diffs)

    if safe:
      count += 1
  print(count)

