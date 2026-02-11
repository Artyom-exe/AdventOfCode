curr = 50   # position initiale du cadran
mdp = 0     # nombre total de passages par 0

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        # Direction ('R' ou 'L') et nombre de pas
        directions = line[0]
        steps = int(line[1:])

        if directions == "R":
            # Distance jusqu'à 0 en allant à droite
            distance = (100 - curr) % 100

            # Si on dépasse 0 au moins une fois
            if steps > distance:
                first = 1 + distance  # pas nécessaires pour passer sur 0 la première fois
                mdp += 1 + (steps - first) // 100  # premier passage + passages supplémentaires

            # Nouvelle position du cadran
            curr = (curr + steps) % 100

        else:  # direction == "L"
            # Distance jusqu'à 0 en allant à gauche
            distance = curr

            if steps > distance:
                first = distance + 1  # premier passage par 0
                mdp += 1 + (steps - first) // 100

            curr = (curr - steps) % 100

# Total des passages par 0
print(mdp)
