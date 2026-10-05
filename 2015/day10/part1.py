inpt = ""

with open("input.txt") as f:
  for line in f:
    inpt = line.strip()

for _ in range(50):
  i = 0
  new_inpt = []
  count = 0
  inpt_lenght = len(inpt)
  while i < inpt_lenght:
    count += 1
    if i+1 < inpt_lenght:
      if inpt[i] != inpt[i+1]:
        new_inpt.append(str(count) + inpt[i])
        count = 0
    else:
      new_inpt.append(str(count) + inpt[i])
    i += 1
  inpt = "".join(new_inpt)

print(len(inpt))


