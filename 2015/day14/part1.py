greatest_distance = float("-inf")


def distance(speed, fly_time, rest_time, duration):

    cycle_duration = fly_time + rest_time
    number_of_cycles = duration // cycle_duration
    remaining_time = duration % cycle_duration

    return speed * (fly_time * number_of_cycles + min(remaining_time, fly_time))


with open("input.txt") as f:
    for line in f:
        words = line.strip().split()
        speed, fly_time, rest_time = map(int, (words[3], words[6], words[13]))
        greatest_distance = max(
            greatest_distance, distance(speed, fly_time, rest_time, 2503)
        )
print(greatest_distance)


# CLAUDE'S SOLUTION
# import re


# def distance(speed, fly_time, rest_time, duration):
#     full_cycles, remaining = divmod(duration, fly_time + rest_time)
#     return speed * (full_cycles * fly_time + min(remaining, fly_time))


# with open("input.txt") as f:
#     reindeers = [tuple(map(int, re.findall(r"\d+", line))) for line in f]
# print(reindeers)

# print(max(distance(*r, 2503) for r in reindeers))
