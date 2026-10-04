def permute(lst):
  if len(lst) <= 1:
    return [lst]
  permutations = []
  for elem in lst:
    rest = [n for n in lst if elem != n]
    for sub_perm in permute(rest):
      permutations.append([elem] + sub_perm)
  return permutations

routes = dict()
towns = set()

with open("input.txt") as f:
  for line in f:

    a, rest = line.strip().split(' to ')
    b, dist = rest.split(' = ')
    
    routes[(a, b)] = routes[(b, a)] = int(dist)
    towns.update((a, b))

longest_distance = max(
    sum(routes[(p[i], p[i+1])] for i in range(len(p) - 1))
    for p in permute(towns)
    )
print(longest_distance)
