literals = 0
memory = 0

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        literals += len(line)

        i = 1  # on saute le guillemet d'ouverture
        while i < len(line) - 1:  # on s'arrête avant le guillemet de fermeture
            if line[i] == "\\":
                if line[i + 1] == "x":
                    i += 3  # \x9d = 4 caractères : +3 ici, +1 plus bas
                else:
                    i += 1  # \\ ou \" = 2 caractères : +1 ici, +1 plus bas
            i += 1
            memory += 1

print(literals - memory)

  # CLAUDE'S SOLUTION

# import ast

# literals = 0
# memory = 0

# with open("input.txt") as f:
#     for line in f:
#         line = line.strip()
#         literals += len(line)                    # caractères du code, guillemets inclus
#         memory += len(ast.literal_eval(line))    # caractères de la vraie chaîne

# print(literals - memory)