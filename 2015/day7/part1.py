instructions = dict()

def get_value(wire):
  if wire.isdigit():
    return int(wire)
  else:
    parts = instructions[wire].split()
    if len(parts) == 1:
      return get_value(parts[0])
    elif len(parts) == 2:
      return ~get_value(parts[1]) % 65536

    



with open('input.txt') as f:
  for line in f:
    left, right = line.strip().split(' -> ')
    instructions[right] = left
    print(get_value(right))
    