with open('input.txt') as f:
  document = f.readline().strip()

digits = []
i = 0

while i < len(document):
  if document[i] == '{':
    direct_document = ""
    save_index = i
    depth = 0
    while True:
      if document[i] == '{' or document[i] == '[':
        depth += 1
      elif document[i] == '}' or document[i] == ']':
        depth -= 1
      elif depth == 1:
        direct_document += document[i]
      if depth == 0:
        break 
      i += 1

    if ':\"red\"' not in direct_document:
      i = save_index
    
  if document[i].isdigit():
    new_digit = ""
    if i > 0 and document[i-1] == '-':
      new_digit += document[i-1]
    while document[i].isdigit():
      new_digit += document[i]
      i+=1
    digits.append(int(new_digit))
  else:
    i+=1

print(sum(digits))

# CLAUDE'S SOLUTION
# import json

# def total(node):
#     if isinstance(node, int):
#         return node
#     if isinstance(node, list):
#         return sum(total(x) for x in node)
#     if isinstance(node, dict):
#         if "red" in node.values():
#             return 0
#         return sum(total(v) for v in node.values())
#     return 0

# with open('input.txt') as f:
#     data = json.load(f)

# print(total(data))