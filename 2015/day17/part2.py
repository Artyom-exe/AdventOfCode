def count_way(containers, liters, taken):
    if liters == 0:
        sizes.append(taken)
        return 1
    if liters < 0 or not containers:
        return 0
    return count_way(containers[1:], liters - containers[0], taken + 1) + count_way(
        containers[1:], liters, taken
    )


sizes = []

with open("input.txt") as f:
    containers = [int(n) for n in f]

count_way(containers, 150, 0)

print(sizes.count(min(sizes)))


# CLAUDE'S SOLUTION
# def combo_sizes(containers, liters, taken=0):
#     if liters == 0:
#         return [taken]
#     if liters < 0 or not containers:
#         return []
#     first, rest = containers[0], containers[1:]
#     return combo_sizes(rest, liters - first, taken + 1) + combo_sizes(rest, liters, taken)
#
#
# with open("input.txt") as f:
#     containers = [int(n) for n in f]
#
# sizes = combo_sizes(containers, 150)
# print(sizes.count(min(sizes)))
