instructions = {}
cache = {}

def get_value(wire):
    if wire.isdigit():
        return int(wire)
    if wire in cache:
        return cache[wire]

    parts = instructions[wire].split()

    if len(parts) == 1:
        result = get_value(parts[0])
    elif len(parts) == 2:
        result = ~get_value(parts[1]) % 65536
    else:
        left, op, right = parts
        if op == 'AND':
            result = get_value(left) & get_value(right)
        elif op == 'OR':
            result = get_value(left) | get_value(right)
        elif op == 'LSHIFT':
            result = get_value(left) << int(right)
        else:
            result = get_value(left) >> int(right)

    cache[wire] = result
    return result


with open('input.txt') as f:
    for line in f:
        left, right = line.strip().split(' -> ')
        instructions[right] = left

# PART2
a = get_value('a')
instructions['b'] = str(a) 

cache = {}

print(get_value('a'))

# CLAUDE'S SOLUTION

# part1_answer = get_value('a')

# cache.clear()
# instructions['b'] = str(part1_answer)

# part2_answer = get_value('a')
# print(part2_answer)
