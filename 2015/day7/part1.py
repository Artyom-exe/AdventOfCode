instructions = dict()
cache = dict()

def get_value(wire):
  if wire in cache:
    return cache[wire]
  elif wire.isdigit():
    return int(wire)

  else:
    parts = instructions[wire].split()
    if len(parts) == 1:
      result = get_value(parts[0])
      cache[wire] = result
      return result
      
    elif len(parts) == 2:
      result = ~get_value(parts[1]) % 65536
      cache[wire] = result
      return result

    else:
      if parts[1] == 'AND':
        result = get_value(parts[0]) & get_value(parts[2])
        cache[wire] = result
        return result
      elif parts[1] == 'OR':
        result = get_value(parts[0]) | get_value(parts[2])
        cache[wire] = result
        return result
      elif parts[1] == 'LSHIFT':
        result = get_value(parts[0]) << int(parts[2])
        cache[wire] = result
        return result
      else:
        result = get_value(parts[0]) >> int(parts[2])
        cache[wire] = result
        return result




with open('input.txt') as f:
  for line in f:
    left, right = line.strip().split(' -> ')
    instructions[right] = left
  print(get_value('a'))


# SOLUTION CLAUDE

# instructions = {}
# cache = {}

# def get_value(wire):
#     if wire.isdigit():
#         return int(wire)
#     if wire in cache:
#         return cache[wire]

#     parts = instructions[wire].split()

#     if len(parts) == 1:
#         result = get_value(parts[0])
#     elif len(parts) == 2:
#         result = ~get_value(parts[1]) % 65536
#     else:
#         left, op, right = parts
#         if op == 'AND':
#             result = get_value(left) & get_value(right)
#         elif op == 'OR':
#             result = get_value(left) | get_value(right)
#         elif op == 'LSHIFT':
#             result = get_value(left) << int(right)
#         else:
#             result = get_value(left) >> int(right)

#     cache[wire] = result
#     return result


# with open('input.txt') as f:
#     for line in f:
#         left, right = line.strip().split(' -> ')
#         instructions[right] = left

# print(get_value('a'))