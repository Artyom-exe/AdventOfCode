import re


def distance(speed, fly_time, rest_time, duration):
    full_cycles, remaining = divmod(duration, fly_time + rest_time)
    return speed * (full_cycles * fly_time + min(remaining, fly_time))


with open("input.txt") as f:
    reindeers = [tuple(map(int, re.findall(r"\d+", line))) for line in f]

scores = [0] * len(reindeers)

for second in range(1, 2504):
    distances = [distance(*r, second) for r in reindeers]
    lead = max(distances)
    for i in range(len(distances)):
        if lead == distances[i]:
            scores[i] += 1
print(max(scores))


# CLAUDE'S SOLUTION
# import re
#
# RACE_DURATION = 2503
#
#
# def distance(speed, fly_time, rest_time, duration):
#     full_cycles, remaining = divmod(duration, fly_time + rest_time)
#     return speed * (full_cycles * fly_time + min(remaining, fly_time))
#
#
# with open("input.txt") as f:
#     reindeers = [tuple(map(int, re.findall(r"\d+", line))) for line in f]
#
# scores = [0] * len(reindeers)
#
# for second in range(1, RACE_DURATION + 1):
#     distances = [distance(*r, second) for r in reindeers]
#     lead_distance = max(distances)
#     for i, d in enumerate(distances):
#         if d == lead_distance:
#             scores[i] += 1
#
# print(max(scores))
