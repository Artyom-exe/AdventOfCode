# EXERCICE - toutes les notes >= 10
# Affiche le nom de chaque eleve qui a TOUTES ses notes superieures ou egales a 10.
# Resultat attendu :
# Bob
# Chloe
#
# Contraintes :
# 1. Utilise un drapeau et un break, comme pour les tantes.
# 2. Bonus : refais-le sans drapeau, avec une fonction deja utilisee au jour 5 (any... ou sa cousine).

grades = {
    "Alice": [12, 15, 9],
    "Bob": [14, 11, 16],
    "Chloe": [10, 18, 13],
}

# VERSION 1 - drapeau + break
# for name, lst_grades in grades.items():
#     passed = True
#     for grade in lst_grades:
#         if grade < 10:
#             passed = False
#             break
#     if passed:
#         print(name)

# VERSION 2 - not any : il n'y a aucune note < 10
# for name, lst_grades in grades.items():
#     if not any(grade < 10 for grade in lst_grades):
#         print(name)

# VERSION 3 - all : toutes les notes sont >= 10
# for name, lst_grades in grades.items():
#     if all(grade >= 10 for grade in lst_grades):
#         print(name)


# EXERCICE 2 - une regle differente selon le nom
# Tu prepares une randonnee. Chaque jour donne quelques infos de la meteo et du groupe.
# Compare chaque info a LIMITS, avec une regle qui depend du nom de l'info :
# - temperature, sun : la valeur doit etre STRICTEMENT plus grande que la limite
# - wind, rain       : la valeur doit etre STRICTEMENT plus petite que la limite
# - tout le reste    : la valeur doit etre EXACTEMENT egale a la limite
# Une info absente ne compte pas : on ne la connait pas.
# Affiche le nom de chaque jour ou TOUTES les infos donnees respectent leur regle.
#
# Resultat attendu :
# Monday
# Wednesday
#
# Contraintes :
# 1. Ecris une fonction is_ok(name, value) qui renvoie True ou False pour UNE info.
#    Le if / elif ne regarde que le name, la comparaison se fait a l'interieur.
# 2. Utilise LIMITS[name], jamais LIMITS["wind"] ecrit en dur.
# 3. Pour chaque jour, utilise is_ok avec un drapeau, ou avec all.
# 4. Bonus : remplace name == "wind" or name == "rain" par une version plus courte avec in.
#
# Piege : regarde bien Thursday.

LIMITS = {
    "temperature": 15,
    "sun": 4,
    "wind": 30,
    "rain": 5,
    "people": 4,
}

days = [
    "Monday: temperature: 18, wind: 10, people: 4",
    "Tuesday: sun: 2, rain: 0, people: 4",
    "Wednesday: temperature: 22, rain: 3, sun: 7",
    "Thursday: wind: 30, temperature: 25, people: 4",
    "Friday: people: 5, sun: 9, rain: 1",
]


def is_ok(name, value):
    if name in ("temperature", "sun"):
        return value > LIMITS[name]
    elif name in ("wind", "rain"):
        return value < LIMITS[name]
    else:
        return value == LIMITS[name]


for line in days:
    day, data = line.strip().split(": ", 1)
    pairs = (pair.split(": ") for pair in data.split(", "))
    if all(is_ok(name, int(value)) for name, value in pairs):
        print(day)
