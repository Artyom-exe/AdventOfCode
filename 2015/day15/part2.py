import re
from math import prod

with open("input.txt") as f:
    ingredients = [tuple(map(int, re.findall(r"-?\d+", line))) for line in f]


def splits(nb_ingredients, total):
    if nb_ingredients <= 1:
        return [[total]]
    distribution = []
    for first in range(total + 1):
        remaining_spoons = total - first
        remaining_ingredients = nb_ingredients - 1
        for sub_split in splits(remaining_ingredients, remaining_spoons):
            distribution.append([first] + sub_split)
    return distribution


def score(split, ingredients):
    return prod(
        max(0, sum(split[i] * ingredients[i][p] for i in range(len(split))))
        for p in range(4)
    )


def calories(split, ingredients):
    return sum(split[i] * ingredients[i][4] for i in range(len(split)))


print(
    max(
        score(split, ingredients)
        for split in splits(len(ingredients), 100)
        if calories(split, ingredients) == 500
    )
)


# CLAUDE'S SOLUTION
# import re
# from math import prod
#
# with open("input.txt") as f:
#     ingredients = [tuple(map(int, re.findall(r"-?\d+", line))) for line in f]
#
#
# def splits(nb_ingredients, total):
#     if nb_ingredients == 1:
#         return [[total]]
#     return [
#         [first] + rest
#         for first in range(total + 1)
#         for rest in splits(nb_ingredients - 1, total - first)
#     ]
#
#
# def property_total(split, ingredients, p):
#     return sum(spoons * ingredient[p] for spoons, ingredient in zip(split, ingredients))
#
#
# def score(split, ingredients):
#     return prod(max(0, property_total(split, ingredients, p)) for p in range(4))
#
#
# print(max(
#     score(s, ingredients)
#     for s in splits(len(ingredients), 100)
#     if property_total(s, ingredients, 4) == 500
# ))
