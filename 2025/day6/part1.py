def grab_number_in_block(line: str, j: int, a: int, b: int) -> int | None:
    """
    Prend un nombre sur 'line' autour de la colonne j, MAIS sans sortir du bloc [a, b).
    Retourne None si aucun nombre dans ce bloc sur cette ligne.
    """
    # Si j est hors bloc, impossible
    if j < a or j >= b:
        return None

    # 1) On se décale à gauche tant que c'est un espace, MAIS sans dépasser a
    k = j
    while k >= a and line[k] == " ":
        k -= 1

    # Si on n'a pas trouvé de chiffre dans le bloc
    if k < a or not line[k].isdigit():
        return None

    # 2) On trouve le début du nombre (sans dépasser a)
    left = k
    while left >= a and line[left].isdigit():
        left -= 1
    left += 1

    # 3) On trouve la fin du nombre (sans dépasser b)
    right = k
    while right < b and line[right].isdigit():
        right += 1

    return int(line[left:right])


with open("input.txt", "r") as f:
    lines = [line.rstrip("\n") for line in f]
    lines = [ln for ln in lines if ln.strip() != ""]

H = len(lines)
W = max(len(ln) for ln in lines)
lines = [ln.ljust(W) for ln in lines]

op_line = lines[-1]

# 1) Colonnes séparatrices = colonnes où TOUTES les lignes sont des espaces
sep = set()
for j in range(W):
    if all(lines[i][j] == " " for i in range(H)):
        sep.add(j)

# 2) Liste des blocs [a,b) = zones non séparées
blocks = []
j = 0
while j < W:
    while j < W and j in sep:
        j += 1
    if j >= W:
        break
    a = j
    while j < W and j not in sep:
        j += 1
    b = j
    blocks.append((a, b))

# Helper: trouver le bloc qui contient une colonne j
def find_block(j: int) -> tuple[int, int] | None:
    for a, b in blocks:
        if a <= j < b:
            return (a, b)
    return None

total = 0

# 3) Pour chaque opérateur, calculer la colonne/problème
for j, ch in enumerate(op_line):
    if ch not in "+*":
        continue

    blk = find_block(j)
    if blk is None:
        continue
    a, b = blk

    nums = []
    for i in range(H - 1):  # toutes les lignes sauf la dernière (opérateurs)
        n = grab_number_in_block(lines[i], j, a, b)
        if n is not None:
            nums.append(n)

    # Calcul du résultat du problème
    if ch == "+":
        value = sum(nums)
    else:  # '*'
        value = 1
        for x in nums:
            value *= x

    total += value

print(total)
