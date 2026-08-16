delivered_houses = set()
delivered_houses.add((0,0))

x = 0
y = 0

with open("input.txt", "r") as f:
  for line in f:
    for directions in line:
      if directions == '^':
        x += 1
      elif directions == 'v':
        x -= 1
      elif directions == '>':
        y += 1 
      elif directions == '<':
        y -= 1
      delivered_houses.add((x, y))
      
print(len(delivered_houses))


# SOLUTION CLAUDE

# x, y = 0, 0
# visited = {(x, y)}

# with open("input.txt", "r") as f:
#     for line in f:
#         for direction in line.strip():
#             if direction == '^':
#                 y += 1
#             elif direction == 'v':
#                 y -= 1
#             elif direction == '>':
#                 x += 1
#             elif direction == '<':
#                 x -= 1
#             visited.add((x, y))

# print(len(visited))