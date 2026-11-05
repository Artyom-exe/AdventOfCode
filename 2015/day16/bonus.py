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
for name, lst_grades in grades.items():
    if all(grade >= 10 for grade in lst_grades):
        print(name)
