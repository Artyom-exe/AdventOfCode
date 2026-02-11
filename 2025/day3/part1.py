# Total final : la somme du meilleur "nombre à 2 chiffres" produit par chaque ligne
total_joltage = 0

# Lecture du fichier ligne par ligne
with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        
        # Ignore les lignes vides éventuelles
        if not line:
            continue  

        # max_left : plus grand chiffre rencontré jusqu’ici (à gauche)
        # best_pair : meilleur nombre à 2 chiffres formé jusqu’ici
        max_left = -1    
        best_pair = -1   

        # Parcourt chaque chiffre de la ligne
        for ch in line:
            d = int(ch)  # Convertit le caractère en entier

            # Si on a déjà un chiffre à gauche, on peut former un nombre à 2 chiffres
            if max_left != -1:
                # Forme le nombre : (plus grand chiffre rencontré) * 10 + chiffre actuel
                val = max_left * 10 + d
                
                # On garde seulement le maximum
                if val > best_pair:
                    best_pair = val

            # On met à jour le plus grand chiffre rencontré jusqu'ici
            # (cela maximise les prochains couples formés)
            if d > max_left:
                max_left = d

        # Ajoute le meilleur nombre trouvé pour cette ligne au total général
        total_joltage += best_pair

# Affiche le total final toutes lignes confondues
print(total_joltage)
