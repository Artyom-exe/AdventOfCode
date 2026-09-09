# lights_on = set()

# with open("input.txt", "r") as f:
#   for line in f:
#     line = line.strip().split()

#     if len(line) == 5:
#       del line[0]

#     x = line[1].split(',')[0]
#     y = line[1].split(',')[1]
#     start = (int(x), int(y))

#     rx = line[3].split(',')[0]
#     ry = line[3].split(',')[1]
#     end = (int(rx), int(ry))

#     if line[0] == 'on':
#       for x in range(start[0], end[0] + 1):
#         for y in range(start[1], end[1] + 1):
#           lights_on.add((x, y))

#     elif line[0] == 'off':
#       for x in range(start[0], end[0] + 1):
#         for y in range(start[1], end[1] + 1):
#           if (x, y) in lights_on:
#             lights_on.remove((x, y))

#     else:
#       for x in range(start[0], end[0] + 1):
#         for y in range(start[1], end[1] + 1):
#           if (x, y) in lights_on:
#             lights_on.remove((x, y))
#           else:
#             lights_on.add((x, y))
  
#   print(len(lights_on))


grid = [[False] * 1000 for _ in range(1000)]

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
                    grid[x][y] = True
                elif action == "off":
                    grid[x][y] = False
                else:
                    grid[x][y] = not grid[x][y]

print(sum(row.count(True) for row in grid))
