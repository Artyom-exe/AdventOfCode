total_literals = 0
total_encoded = 0

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        total_literals += len(line)
        new_string = "\""

        for c in line:

          if c == "\"":
            new_string += "\\\""
          elif c == "\\":
            new_string += "\\\\"
          else:
            new_string += c
        new_string += "\""
        total_encoded += len(new_string)
print(total_encoded - total_literals)

# CLAUDE'S SOLUTION
# total_literals = 0
# total_encoded = 0
#
# with open("input.txt") as f:
#     for line in f:
#         line = line.strip()
#         total_literals += len(line)
#         total_encoded += 2 + line.count('"') + line.count('\\') + len(line)
#
# print(total_encoded - total_literals)
