total = 0

with open("input.txt", "r") as f:
  for line in f:
    line = line.strip().split('x')

    l = int(line[0])
    w = int(line[1])
    h = int(line[2])

    side1 = l*w
    side2 = w*h
    side3 = h*l

    min_side = min(side1, side2, side3)

    result = 2*side1 + 2*side2 + 2*side3 + min_side
    total += result

  print(total)

  # SOLUTION CLAUDE

# total = 0

# with open("input.txt", "r") as f:
#     for line in f:
#         l, w, h = map(int, line.strip().split('x'))

#         side1, side2, side3 = l*w, w*h, h*l
#         surface_area = 2*side1 + 2*side2 + 2*side3
#         slack = min(side1, side2, side3)

#         total += surface_area + slack

# print(total)