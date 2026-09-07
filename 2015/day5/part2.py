nice_count = 0

with open('input.txt', 'r') as f:
  for line in f:
    line = line.strip()

    # FIRST METHOD
    # has_pair = False
    # for i in range(len(line) - 1):
    #   j = i+1
    #   curr_pair = line[i] + line[j]
    #   if line.find(curr_pair, j+1) != -1:
    #     has_pair = True
    
    # SECOND METHOD
    has_pair = any(line.find(line[i] + line[i+1], i+2) != -1 for i in range(len(line) - 1))

    has_repeat = any(line[i] == line[i+2] for i in range(len(line) - 2))

    if has_pair and has_repeat:
      nice_count += 1

  print(nice_count)

# CLAUDE SOLUTION

# def is_nice(line):
#     has_pair = any(
#         pair in line[i+2:]
#         for i in range(len(line) - 1)
#         if (pair := line[i:i+2])
#     )
#     has_repeat = any(line[i] == line[i+2] for i in range(len(line) - 2))
#     return has_pair and has_repeat

# with open('input.txt') as f:
#     nice_count = sum(is_nice(line.strip()) for line in f)

# print(nice_count)
