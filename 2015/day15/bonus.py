# RECURSION : AC/DC
# A - Arret    : le plus petit cas, dont on connait la reponse sans calculer
# C - Choisis  : la boucle sur les choix possibles a ce niveau
# D - Delegue  : l'appel recursif sur ce qui reste apres le choix
# C - Colle    : coller le choix devant chaque reponse recue, puis renvoyer le tout


# EXERCICE 1 - codes(n)
# Renvoie tous les codes de longueur n faits uniquement de 0 et de 1, en strings.
# codes(1) -> ['0', '1']
# codes(2) -> ['00', '01', '10', '11']
# codes(3) -> ['000', '001', '010', '011', '100', '101', '110', '111']

# def codes(n):
#     if n <= 1:
#         return ["0", "1"]
#     lst = []
#     for d in "01":
#         for c in codes(n - 1):
#             lst.append(d + c)
#     return lst


# print(codes(2))


# EXERCICE 2 - codes(n, letters)
# Meme chose, mais avec les caracteres de letters au lieu de 0 et 1.
# codes(1, "abc") -> ['a', 'b', 'c']
# codes(2, "abc") -> ['aa', 'ab', 'ac', 'ba', 'bb', 'bc', 'ca', 'cb', 'cc']
# codes(2, "01")  -> ['00', '01', '10', '11']
# len(codes(3, "abc")) -> 27, car 3 choix par position et 3 positions : 3 ** 3

# def codes(n, letters):
#     if n <= 1:
#         return list(letters)
#     lst = []
#     for c in letters:
#         for d in codes(n - 1, letters):
#             lst.append(c + d)
#     return lst


# print(len(codes(3, "abc")))


# EXERCICE 3 - stairs(n)
# Tu montes un escalier de n marches. A chaque pas, tu montes 1 marche ou 2 marches.
# Renvoie toutes les facons de monter, chacune sous forme de liste de pas.
# stairs(1) -> [[1]]
# stairs(2) -> [[1, 1], [2]]
# stairs(3) -> [[1, 1, 1], [1, 2], [2, 1]]
# len(stairs(4)) -> 5
#
# Pieges :
# - Arret : combien de facons de monter un escalier de 0 marche ?
#   Une seule : ne rien faire. Comment ecrire une seule facon qui ne contient aucun pas ?
# - Delegue : apres un pas de 2, ce qui reste n'est plus n - 1.
# - Avec 1 seule marche restante, un pas de 2 est impossible : il faut l'empecher.


# def stairs(n):
#     if n == 0:
#         return [[]]
#     ways = []
#     for step in (1, 2):
#         if step <= n:
#             for rest in stairs(n - step):
#                 ways.append([step] + rest)
#     return ways


# print(stairs(2))


# EXERCICE 4 - change(n, coins)
# Tu dois payer exactement n euros avec des pieces. Les valeurs possibles sont dans coins.
# Renvoie toutes les facons de payer, chacune sous forme de liste de pieces, dans l'ordre ou tu les donnes.
# change(3, (1, 2))     -> [[1, 1, 1], [1, 2], [2, 1]]
# change(4, (1, 3))     -> [[1, 1, 1, 1], [1, 3], [3, 1]]
# change(7, (2, 5))     -> [[2, 5], [5, 2]]
# change(1, (2, 5))     -> []
# len(change(10, (1, 2, 5))) -> 128
#
# A ecrire SEUL, sans regarder les exercices au-dessus. Seulement AC/DC.
# Question a te poser : pourquoi change(1, (2, 5)) renvoie [] et pas [[]] ?


def change(n, coins):
    if n == 0:
        return [[]]
    ways = []
    for coin in coins:
        if coin <= n:
            for rest in change(n - coin, coins):
                ways.append([coin] + rest)
    return ways
