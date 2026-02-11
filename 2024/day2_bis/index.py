def is_safe(levels):
    diffs = [b - a for a, b in zip(levels, levels[1:])]
    increasing = all(d > 0 for d in diffs)
    decreasing = all(d < 0 for d in diffs)
    safe = (decreasing or increasing) and all(1 <= abs(d) <= 3 for d in diffs)
    return safe

count = 0
with open('input.txt', 'r') as f:
  for line in f:
    levels = list(map(int, line.strip().split()))
    if is_safe(levels):
      count += 1
    else: 
      for i in range(len(levels)):
        new_levels = levels[:i] + levels[i + 1:]
        if is_safe(new_levels):
          count += 1
          break
print(count)
    

    


