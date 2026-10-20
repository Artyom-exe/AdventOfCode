from itertools import permutations

routes = dict()
towns = set()

with open("input.txt") as f:
    for line in f:
        line = line.strip().split("to")
        point_a = line[0].strip()
        point_b = line[1].split("=")[0].strip()
        distance = int(line[1].split("=")[1])

        routes[(point_a, point_b)] = distance
        routes[(point_b, point_a)] = distance

    for key in routes:
        towns.add(key[0])

    shortess_distance = float("inf")

    for p in permutations(towns):
        total_distance = 0
        for i in range(len(p) - 1):
            total_distance += routes[(p[i], p[i + 1])]
        shortess_distance = min(total_distance, shortess_distance)

    print(shortess_distance)

# CLAUDE'S SOLUTION
# from itertools import permutations
#
# routes = dict()
# towns = set()
#
# with open("input.txt") as f:
#     for line in f:
#         a, rest = line.strip().split(' to ')
#         b, dist = rest.split(' = ')
#         routes[(a, b)] = routes[(b, a)] = int(dist)
#         towns.update((a, b))
#
# shortest_distance = min(
#     sum(routes[(p[i], p[i + 1])] for i in range(len(p) - 1))
#     for p in permutations(towns)
# )
#
# print(shortest_distance)

# EXERCICE RECURSION - permute : genere toutes les permutations d'une liste, sans itertools
# def permute(lst):
#   if len(lst) <= 1:
#     return [lst]
#   permutations = []
#   for elem in lst:
#     rest = [n for n in lst if n != elem]
#     for sub_perm in permute(rest):
#       permutations.append([elem] + sub_perm)
#   return permutations

# EXERCICE RECURSION - total : somme les elements d'une liste, sans sum()
# lst = [1, 2, 3, 4]

# def total(lst):
#   if len(lst) == 1:
#     return lst[0]
#   if len(lst) == 0:
#     return 0

#   first = lst[0]
#   rest = lst[1:]
#   return first + total(rest)

# print(total(lst))
