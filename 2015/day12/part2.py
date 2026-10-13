with open('test.txt') as f:
  json = f.readline().strip()


contain_red = ""
digits = []
i = 0

while i < len(json):
  if json[i] == '{':
    save_index = i
    depth = 0
    while True:
      if json[i] == '{':
        depth += 1
      elif json[i] == '}':
        depth -= 1
      if depth == 0:
        break
      contain_red += json[i]
      i += 1

    if 'red' not in contain_red:
      i = save_index
    
    contain_red = ""
    
  if json[i].isdigit():
    new_digit = ""
    if i > 0 and json[i-1] == '-':
      new_digit += json[i-1]
    while json[i].isdigit():
      new_digit += json[i]
      i+=1
    digits.append(int(new_digit))
  else:
    i+=1

print(sum(digits))

# CLAUDE'S SOLUTION
# import re
#
# with open('input.txt') as f:
#     json = f.readline().strip()
#
# numbers = re.findall(r'-?\d+', json)
# print(sum(int(n) for n in numbers))