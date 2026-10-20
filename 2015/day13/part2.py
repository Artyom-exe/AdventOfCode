from itertools import permutations

happiness = {}
guests = set()

with open("input.txt") as f:
    for line in f:
        words = line.strip().rstrip(".").split()
        a, sign, amount, b = words[0], words[2], int(words[3]), words[-1]
        happiness[(a, b)] = amount if sign == "gain" else -amount
        guests.add(a)

for guest in guests:
    happiness[(guest, "Thomas")] = happiness[("Thomas", guest)] = 0
guests.add("Thomas")


def score(order):
    return sum(
        happiness[(order[i], order[i - 1])] + happiness[(order[i - 1], order[i])]
        for i in range(len(order))
    )


print(max(score(p) for p in permutations(guests)))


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
# guests.add('Thomas')
#
# def score(order):
#     return sum(
#         happiness.get((order[i], order[i - 1]), 0) + happiness.get((order[i - 1], order[i]), 0)
#         for i in range(len(order))
#     )
#
# print(max(score(p) for p in permutations(guests)))
