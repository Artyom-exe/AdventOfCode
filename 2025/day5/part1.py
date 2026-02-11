with open("input.txt", "r") as f:
  ranges = []
  candidates = []
  result = 0

  for line in f:
    if "-" in line:
      a, b = line.strip().split("-")
      ranges.append([int(a), int(b)])
    elif line.strip().isdigit():
      candidates.append(int(line))

  for candidate in candidates:
    for r in ranges:
      if r[0] <= candidate and candidate <= r[1]:
        result += 1
        break
  print(result)

    