# REVISION - a faire de memoire, SANS regarder part1.py ni part2.py
#
# Tu as une carte cadeau de 20 euros. Elle doit etre depensee EXACTEMENT : pas 19, pas 21.
# Chaque produit du magasin ne peut etre achete qu'UNE seule fois.
# Deux produits identiques (meme nom, meme prix) sont deux produits differents.
#
# A. De combien de facons peux-tu depenser exactement 20 euros ?
# B. Le magasin limite le panier a 3 produits maximum (3, c'est accepte).
#    De combien de facons peux-tu depenser exactement 20 euros maintenant ?
# C. Quel est le plus petit nombre de produits pour depenser exactement 20 euros ?
#    Combien de facons utilisent ce nombre-la ?
#
# Resultat attendu :
# A -> 8
# B -> 5
# C -> 2 produits, 1 facon
#
# Contraintes :
# 1. Avant le code, reponds en commentaire : peut-on racheter un produit ?
#    Donc : boucle sur les choix, ou prendre / sauter ?
# 2. Version 1 : une fonction recursive qui renvoie un NOMBRE de facons.
# 3. Version 2 : une fonction recursive qui renvoie la LISTE des paniers,
#    chaque panier etant la liste des noms des produits. Affiche les paniers de B.
# 4. Pour B, ne filtre pas les paniers a la fin : ajoute un parametre qui compte
#    les produits deja dans le panier, et arrete-toi des qu'il y en a trop.
# 5. Pas de variable globale.
#
# Deux pieges, a toi de les trouver.

BUDGET = 20

products = [
    ("book", 12),
    ("pen", 3),
    ("pen", 3),
    ("mug", 8),
    ("poster", 5),
    ("cap", 9),
    ("socks", 4),
    ("lamp", 25),
]


# Exercice A

# def how_many_ways(products, BUDGET):
#     if BUDGET == 0:
#         return 1
#     if BUDGET < 0:
#         return 0
#     if len(products) == 0:
#         return 0

#     take = how_many_ways(products[1:], BUDGET - products[0][1])
#     skip = how_many_ways(products[1:], BUDGET)

#     return take + skip


# print(how_many_ways(products, BUDGET))


# Exercice B

# def how_many_ways(products, BUDGET, taken=0):
#     if taken > 3:
#         return 0
#     if BUDGET == 0:
#         return 1
#     if BUDGET < 0:
#         return 0
#     if len(products) == 0:
#         return 0

#     take = how_many_ways(products[1:], BUDGET - products[0][1], taken + 1)
#     skip = how_many_ways(products[1:], BUDGET, taken)

#     return take + skip


# print(how_many_ways(products, BUDGET))


# Exercice C - version 1 : liste globale

# sizes = []


# def how_many_ways(products, BUDGET, taken=0):

#     if BUDGET == 0:
#         sizes.append(taken)
#         return 1
#     if BUDGET < 0:
#         return 0
#     if len(products) == 0:
#         return 0

#     take = how_many_ways(products[1:], BUDGET - products[0][1], taken + 1)
#     skip = how_many_ways(products[1:], BUDGET, taken)

#     return take + skip


# how_many_ways(products, budget)

# print(min(sizes), "ways:", sizes.count(min(sizes)))


# Exercice C


# def cart_sizes(products, budget, taken=0):
#     if budget == 0:
#         return [taken]
#     if budget < 0:
#         return []
#     if len(products) == 0:
#         return []

#     take = cart_sizes(products[1:], budget - products[0][1], taken + 1)
#     skip = cart_sizes(products[1:], budget, taken)

#     return take + skip


# sizes = cart_sizes(products, BUDGET)
# smallest = min(sizes)

# print(smallest, "produits,", sizes.count(smallest), "facon")


# Exercice B - version 2


def cart_list(products, budget, taken=0):
    if taken > 3:
        return []
    if budget == 0:
        return [[]]
    if budget < 0:
        return []
    if len(products) == 0:
        return []

    name, price = products[0]

    take = []
    for cart in cart_list(products[1:], budget - price, taken + 1):
        take.append([name] + cart)

    skip = cart_list(products[1:], budget, taken)

    return take + skip


for cart in cart_list(products, BUDGET):
    print(cart)
