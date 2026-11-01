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
        print(sue, pairs)
        exit()
