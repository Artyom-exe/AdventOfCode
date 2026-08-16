x, y = 0, 0
rx, ry = 0, 0 
visited = {(x, y)}

with open("input.txt", "r") as f:
    for line in f:
        for i, direction in enumerate(line.strip()):
          if i % 2 == 0:
            if direction == '^':
                y += 1
            elif direction == 'v':
                y -= 1
            elif direction == '>':
                x += 1
            elif direction == '<':
                x -= 1
            visited.add((x, y))
          else:
            if direction == '^':
                ry += 1
            elif direction == 'v':
                ry -= 1
            elif direction == '>':
                rx += 1
            elif direction == '<':
                rx -= 1
            visited.add((rx, ry))

print(len(visited))


# SOlUTION CLAUDE

# moves = {'^': (0, 1), 'v': (0, -1), '>': (1, 0), '<': (-1, 0)}

# santa = (0, 0)
# robot = (0, 0)
# visited = {santa}

# with open("input.txt", "r") as f:
#     for line in f:
#         for i, direction in enumerate(line.strip()):
#             dx, dy = moves[direction]
#             if i % 2 == 0:
#                 santa = (santa[0] + dx, santa[1] + dy)
#                 visited.add(santa)
#             else:
#                 robot = (robot[0] + dx, robot[1] + dy)
#                 visited.add(robot)

# print(len(visited))