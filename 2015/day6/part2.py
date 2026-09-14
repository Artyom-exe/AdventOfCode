grid = [[0] * 1000 for _ in range(1000)]

with open("input.txt") as f:
  for raw_line in f:
    parts = raw_line.strip().split()
    if parts[0] == "turn":
      action = parts[1]
      coords = parts[2], parts[4]
    else:
      action = "toggle"
      coords = parts[1], parts[3]

    x1, y1 = map(int, coords[0].split(','))
    x2, y2 = map(int, coords[1].split(','))

    for x in range(x1, x2 + 1):
      for y in range(y1, y2 + 1):
        if action == "on":
          grid[x][y] += 1
        elif action == "off":
          if grid[x][y] > 0:
            grid[x][y] -= 1
        else:
          grid[x][y] += 2
    
  print(sum(sum(row) for row in grid))


  # SOLUTION CLAUDE

# grid = [[0] * 1000 for _ in range(1000)]

# with open("input.txt") as f:
#     for raw_line in f:
#         parts = raw_line.strip().split()
#         if parts[0] == "turn":
#             action = parts[1]
#             coords = parts[2], parts[4]
#         else:
#             action = "toggle"
#             coords = parts[1], parts[3]

#         x1, y1 = map(int, coords[0].split(','))
#         x2, y2 = map(int, coords[1].split(','))

#         delta = {"on": 1, "off": -1, "toggle": 2}[action]

#         for x in range(x1, x2 + 1):
#             for y in range(y1, y2 + 1):
#                 grid[x][y] = max(0, grid[x][y] + delta)

# print(sum(sum(row) for row in grid))
