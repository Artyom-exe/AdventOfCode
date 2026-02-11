total_joltage = 0       # Somme finale des meilleurs joltages (12 chiffres) pour chaque ligne

with open("input.txt", "r") as f:
  for line in f:
    line = line.strip()
    if not line:
      continue           # Ignore les lignes vides

    stack = []           # Pile contenant la meilleure sous-séquence de chiffres dans l’ordre
    k = 12               # On doit garder exactement 12 chiffres
    to_remove = len(line) - k   # Nombre total de chiffres à supprimer pour atteindre la taille 12

    # Lecture de chaque chiffre de la ligne, dans l'ordre
    for ch in line:

      # Tant qu'on peut encore supprimer ET que le dernier chiffre stocké est plus petit
      # que le chiffre courant, on le retire pour augmenter le nombre final.
      while stack and stack[-1] < ch and to_remove > 0:
        stack.pop()
        to_remove -= 1

      # On ajoute toujours le chiffre courant à la pile
      stack.append(ch)

    # Si on n’a pas réussi à supprimer assez de chiffres pendant le parcours,
    # il faut encore couper la fin de la stack (ce sont les moins utiles).
    if to_remove > 0:
      stack = stack[:-to_remove]

    # On prend exactement les 12 premiers chiffres optimisés
    best_str = "".join(stack[:k])
    best_val = int(best_str)

    # On ajoute ce joltage au total
    total_joltage += best_val

# Affichage du résultat final
print(total_joltage)
