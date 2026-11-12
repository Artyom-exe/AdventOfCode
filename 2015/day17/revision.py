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
