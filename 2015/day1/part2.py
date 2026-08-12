total = 0

with open("input.txt", "r") as f:
  for s in f:
    for i in range(len(s)):
      if s[i] == '(':
        total += 1
      elif s[i] == ')':
        total -= 1
      if total == -1:
        print(i + 1)
        exit()