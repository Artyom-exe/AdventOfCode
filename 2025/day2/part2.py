total_invalid_id = 0   # Somme de tous les IDs invalides trouvés

with open("input.txt", "r") as f:
    for line in f:
        # Chaque ligne contient plusieurs intervalles séparés par des virgules
        parts = line.strip().split(',')

        for part in parts:
            part = part.strip()
            if not part:
                continue  # ignore les morceaux vides

            # On sépare l'intervalle en début et fin : "11-22" → ("11", "22")
            start_str, end_str = part.split('-')
            start = int(start_str)
            end = int(end_str)

            # On parcourt chaque ID dans cet intervalle, inclusivement
            for n in range(start, end + 1):
                s = str(n)           # On analyse l'ID sous forme de chaîne
                length = len(s)      # Sa longueur

                # Impossible d'être un motif répété si la chaîne fait moins de 2 caractères
                if length < 2:
                    continue

                # On essaye toutes les tailles possibles du bloc répété :
                # de 1 jusqu'à la moitié de la chaîne
                for size in range(1, length // 2 + 1):

                    # Le bloc doit s'emboîter parfaitement dans la chaîne complète
                    # Sinon impossible de répéter ce bloc pour reconstruire l'ID
                    if length % size != 0:
                        continue

                    # On prend le bloc possible : le début de l'ID sur "size" caractères
                    block = s[:size]

                    # Vérifie si le bloc répété X fois recrée exactement l'ID entier :
                    # Exemple : "12" * 3 = "121212"
                    if block * (length // size) == s:
                        total_invalid_id += n  # On ajoute cet ID invalide
                        break  # Pas besoin de tester d'autres tailles de bloc

# Affichage du résultat final
print(total_invalid_id)
