total = 0

with open("input.txt", "r") as f:
  for line in f:
    l, w, h = map(int, line.strip().split('x'))
    
    sides  = sorted([l, w, h])
    perimeter = (sides[0] + sides[1])*2
    volume = l*w*h

    total += perimeter + volume

print(total)

# SOLUTION CLAUDE

# total = 0

# with open("input.txt", "r") as f:
#     for line in f:
#         l, w, h = map(int, line.strip().split('x'))
        
#         smallest_two = sorted([l, w, h])[:2]
#         ribbon = sum(smallest_two) * 2
#         bow = l * w * h
        
#         total += ribbon + bow

# print(total)