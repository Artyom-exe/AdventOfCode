with open("input.txt", "r") as f:
  ranges = []
  result = 0

  for line in f:
    if "-" in line:
      a, b = line.strip().split("-")
      ranges.append([int(a), int(b)])

  ranges.sort()
  
  prev_end = ranges[0][1]
  prev_start = ranges[0][0]

  for start, end in ranges[1:]:
    if start <= prev_end:
      prev_end = max(prev_end, end)
    else:
      result += prev_end - prev_start + 1
      prev_start = start
      prev_end = end

  result += prev_end - prev_start + 1

  print(result)
