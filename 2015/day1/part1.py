result = 0

with open("input.txt", "r") as f:
  for c in f:
    for s in c:
      if s == "(":
        result += 1
      else:
        result -= 1
    print(result)