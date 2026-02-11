# Position initiale du cadran
val = 50

# Compteur du nombre de fois où la valeur atteint 0
mdp = 0

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()

        # Ignore les lignes vides
        if not line:
            continue

        # Récupère la direction ('R' ou 'L') et la valeur associée
        directions = line[0]
        steps = int(line[1:])

        # Met à jour la position avec un mouvement circulaire (modulo 100)
        if directions == "R":
            val = (val + steps) % 100
        else:
            val = (val - steps) % 100

        # Si la position tombe sur 0, on incrémente le compteur
        if val == 0:
            mdp += 1

# Affiche le nombre total d'occurrences où la valeur est revenue à 0
print(mdp)
