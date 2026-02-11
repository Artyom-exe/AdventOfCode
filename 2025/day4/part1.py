# On charge toute la grille à partir du fichier d'entrée.
# Chaque ligne est une simple string (on n'a pas besoin de la modifier dans la part 1).
grid = []

with open("input.txt", "r") as f:
    for line in f:
        grid.append(line.strip())  # On enlève le \n et on garde la ligne telle quelle.

# Dimensions de la grille : nombre de lignes et de colonnes.
ROWS, COLS = len(grid), len(grid[0])

# Les 8 directions possibles autour d'une cellule (voisins orthogonaux et diagonaux).
directions = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

count = 0  # Nombre total de rouleaux accessibles.

# On parcourt toute la grille, case par case.
for r in range(ROWS):
    for c in range(COLS):

        # On ne s'intéresse qu'aux rouleaux '@'.
        if grid[r][c] != "@":
            continue  # Si ce n'est pas un rouleau, on passe à la case suivante.
        
        neighbors = 0  # Compteur de rouleaux autour de celui-ci.

        # On regarde toutes les directions autour de la cellule.
        for dr, dc in directions:
            nr, nc = r + dr, c + dc  # Position du voisin.

            # Vérifie que le voisin est bien dans les limites de la grille.
            if 0 <= nr < ROWS and 0 <= nc < COLS:

                # Si le voisin est lui aussi un '@', on augmente le compteur.
                if grid[nr][nc] == "@":
                    neighbors += 1
        
        # Si un rouleau a moins de 4 voisins '@', il est accessible par un chariot.
        if neighbors < 4:
            count += 1  # On l'ajoute au total.

# Affiche le nombre total de rouleaux accessibles (Partie 1).
print(count)
