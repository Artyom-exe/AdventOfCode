def combination_of_container(containers, liters):
    if liters == 0:
        return 1
    if liters < 0:
        return 0
    if len(containers) == 0:
        return 0
    take = combination_of_container(containers[1:], liters - containers[0])
    skip = combination_of_container(containers[1:], liters)

    return take + skip


with open("input.txt") as f:
    containers = [int(n) for n in f]

print(combination_of_container(containers, 150))


# CLAUDE'S SOLUTION
# def count_ways(containers, liters):
#     if liters == 0:
#         return 1
#     if liters < 0 or not containers:
#         return 0
#     first, rest = containers[0], containers[1:]
#     return count_ways(rest, liters - first) + count_ways(rest, liters)
#
#
# with open("input.txt") as f:
#     containers = [int(n) for n in f]
#
# print(count_ways(containers, 150))
