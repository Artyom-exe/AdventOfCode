# REVISION - a faire de memoire, SANS regarder bonus.py ni part1.py ni part2.py
#
# Tu cherches un appartement. Chaque annonce donne quelques infos.
# Compare chaque info a REQUIREMENTS, avec une regle qui depend du nom de l'info :
# - rooms, balcony    : la valeur doit etre AU MOINS egale a la limite (egal, c'est accepte)
# - price, distance   : la valeur doit etre STRICTEMENT plus petite que la limite
# - parking           : la valeur doit etre EXACTEMENT egale a la limite
# - une info qui n'est PAS dans REQUIREMENTS est ignoree : elle ne fait pas rater l'annonce
# Une info absente de l'annonce ne compte pas : on ne la connait pas.
# Affiche le nom de chaque annonce ou TOUTES les infos donnees respectent leur regle.
#
# Resultat attendu :
# Apt A
# Apt C
# Apt F
#
# Contraintes :
# 1. Ecris une fonction qui dit si UNE info est acceptable (True ou False).
# 2. Version 1 : drapeau + break.
# 3. Version 2 : sans drapeau, avec all.
#
# Deux pieges, a toi de les trouver.

REQUIREMENTS = {
    "rooms": 3,
    "balcony": 1,
    "price": 900,
    "distance": 10,
    "parking": 1,
}

apartments = [
    "Apt A: rooms: 3, price: 850, parking: 1",
    "Apt B: price: 900, rooms: 4, balcony: 1",
    "Apt C: distance: 5, garden: 1, rooms: 5",
    "Apt D: balcony: 0, price: 700, distance: 2",
    "Apt E: parking: 2, rooms: 3, distance: 9",
    "Apt F: balcony: 1, rooms: 3, price: 899",
]


def is_ok(name, value):
    if name in ("rooms", "balcony"):
        return value >= REQUIREMENTS[name]
    elif name in ("price", "distance"):
        return value < REQUIREMENTS[name]
    elif name == "parking":
        return value == REQUIREMENTS[name]
    else:
        return True


# VERSION 1

# for line in apartments:
#     passed = True
#     apartment, features = line.split(": ", 1)
#     features = features.split(", ")
#     for feature in features:
#         name, value = feature.split(": ")
#         value = int(value)
#         if name in ("rooms", "balcony"):
#             if value < REQUIREMENTS[name]:
#                 passed = False
#                 break
#         elif name in ("price", "distance"):
#             if value >= REQUIREMENTS[name]:
#                 passed = False
#                 break
#         elif name == "parking":
#             if value != REQUIREMENTS[name]:
#                 passed = False
#                 break

#     if passed:
#         print(apartment)


# VERSION 2

# for line in apartments:
#     apartment, features = line.strip().split(": ", 1)
#     pairs = (pair.split(": ") for pair in features.split(", "))
#     if all(is_ok(name, int(value)) for name, value in pairs):
#         print(apartment)

# VERSION 3

for line in apartments:
    passed = True
    apartment, features = line.split(": ", 1)
    features = features.split(", ")
    for feature in features:
        name, value = feature.split(": ")
        value = int(value)
        if not is_ok(name, value):
            passed = False
            break
    if passed:
        print(apartment)
