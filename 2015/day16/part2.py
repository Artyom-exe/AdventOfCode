MFCSAM = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

with open("input.txt") as f:
    for line in f:
        sue, things = line.strip().split(": ", 1)
        pairs = things.split(", ")
        potential_sue = True

        for pair in pairs:
            name, value = pair.split(":")
            value = int(value)
            if name in ("cats", "trees"):
                if MFCSAM[name] >= value:
                    potential_sue = False
                    break
            elif name in ("pomeranians", "goldfish"):
                if MFCSAM[name] <= value:
                    potential_sue = False
                    break
            else:
                if MFCSAM[name] != value:
                    potential_sue = False
                    break

        if potential_sue:
            print(sue)


# CLAUDE'S SOLUTION
# MFCSAM = {
#     "children": 3,
#     "cats": 7,
#     "samoyeds": 2,
#     "pomeranians": 3,
#     "akitas": 0,
#     "vizslas": 0,
#     "goldfish": 5,
#     "trees": 3,
#     "cars": 2,
#     "perfumes": 1,
# }


# def matches(name, count):
#     if name in ("cats", "trees"):
#         return count > MFCSAM[name]
#     if name in ("pomeranians", "goldfish"):
#         return count < MFCSAM[name]
#     return count == MFCSAM[name]


# with open("input.txt") as f:
#     for line in f:
#         sue, things = line.strip().split(": ", 1)
#         pairs = (pair.split(": ") for pair in things.split(", "))
#         if all(matches(name, int(count)) for name, count in pairs):
#             print(sue)
