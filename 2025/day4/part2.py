# Lire la grille complète depuis le fichier
grid = []
with open("input.txt", "r") as f:
    for line in f:
        grid.append(list(line.strip()))  # chaque ligne devient une liste modifiable

# Dimensions de la grille
ROWS, COLS = len(grid), len(grid[0])

# Les 8 directions autour d'une case
directions = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

total_removed = 0  # total des rouleaux retirés

while True:
    to_remove = []  # rouleaux à retirer pendant ce tour

    # Parcours complet de la grille
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] != '@':
                continue  # on ne traite que les rouleaux

            neighbors = 0

            # Comptage des voisins
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if grid[nr][nc] == '@':
                        neighbors += 1

            # Si moins de 4 voisins, ce rouleau peut être retiré
            if neighbors < 4:
                to_remove.append((r, c))

    # Si aucun rouleau n'est retirable, on arrête
    if not to_remove:
        break

    # Suppression des rouleaux du tour
    for r, c in to_remove:
        grid[r][c] = "."

    # Mise à jour du total
    total_removed += len(to_remove)

print(total_removed)
