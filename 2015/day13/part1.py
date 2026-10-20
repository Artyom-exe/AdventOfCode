def permute(lst):
    if len(lst) <= 1:
        return [lst]
    permutations = []
    for elem in lst:
        rest = [n for n in lst if n != elem]
        for sub_perm in permute(rest):
            permutations.append([elem] + sub_perm)
    return permutations


happiness = dict()
guests = set()

with open("input.txt") as f:
    for line in f:
        line = line.strip().split()
        guests.add(line[0])
        if line[2] == "lose":
            happiness[(line[0], line[-1][:-1])] = int("-" + line[3])
        else:
            happiness[(line[0], line[-1][:-1])] = int(line[3])

highest_happiness = float("-inf")
for p in permute(guests):
    happiness_score = 0
    for i in range(len(p) - 1):
        happiness_score += happiness[(p[i], p[i + 1])]
        happiness_score += happiness[(p[i + 1], p[i])]
    happiness_score += happiness[(p[0], p[-1])]
    happiness_score += happiness[(p[-1], p[0])]

    if happiness_score > highest_happiness:
        highest_happiness = happiness_score

print(highest_happiness)


# CLAUDE'S SOLUTION
# from itertools import permutations
#
# happiness = {}
# guests = set()
#
# with open('input.txt') as f:
#     for line in f:
#         words = line.strip().rstrip('.').split()
#         a, sign, amount, b = words[0], words[2], int(words[3]), words[-1]
#         happiness[(a, b)] = amount if sign == 'gain' else -amount
#         guests.add(a)
#
# def score(order):
#     return sum(
#         happiness[(order[i], order[i - 1])] + happiness[(order[i - 1], order[i])]
#         for i in range(len(order))
#     )
#
# print(max(score(p) for p in permutations(guests)))
