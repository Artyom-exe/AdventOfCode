with open("input.txt", "r") as f:
  points = 0
  opentoClose = {')':'(', ']':'[', '}':'{', '>':'<'}

  for line in f:
    stack = []
    line = line.strip()
    for c in line:
      if c in opentoClose:
        if not stack or stack[-1] != opentoClose[c]:
          if c == ')':
            points += 3
            break
          if c == ']':
            points += 57
            break
          if c == '}':
            points += 1197
            break
          if c == '>':
            points += 25137
            break
        stack.pop()
      else:
        stack.append(c)
  print(points)