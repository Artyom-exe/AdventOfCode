left, right = [], []
with open("input.txt", "r") as f:
  for line in f:
    a, b = line.strip().split()
    left.append(int(a))
    right.append(int(b))

left.sort()
right.sort()

result = sum(abs(a - b) for a, b in zip(left, right))
print(result) 