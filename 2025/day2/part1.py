invalidId = 0  # Somme des identifiants considérés comme invalides

with open("input.txt", "r") as f:
    for line in f:
        # Chaque ligne contient plusieurs intervalles séparés par des virgules
        parts = line.strip().split(',')

        for part in parts:
            if not part.strip():
                continue  # ignore les morceaux vides

            # On récupère les bornes de l'intervalle (ex: "10-20")
            start_str, end_str = part.strip().split('-')
            start = int(start_str)
            end = int(end_str)

            # On parcourt tous les nombres de l'intervalle, inclusivement
            for n in range(start, end + 1):
                s = str(n)

                # On ne s'intéresse qu'aux nombres avec un nombre de chiffres pair
                if len(s) % 2 != 0:
                    continue

                mid = len(s) // 2
                left = s[:mid]
                right = s[mid:]

                # Si le nombre est composé de deux moitiés identiques (ex: "55", "6464", "123123")
                if left == right:
                    invalidId += n

# Affiche la somme totale des identifiants invalides
print(invalidId)
