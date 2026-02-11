with open("input.txt", "r") as f:
    scores = []

    close_to_open = {')': '(', ']': '[', '}': '{', '>': '<'}
    open_to_points = {'(' : 1, '[': 2, '{': 3, '<': 4}

    for line in f:
        line = line.strip()
        stack = []
        corrupted = False

        for c in line:
            if c in close_to_open:  # closing
                if not stack or stack[-1] != close_to_open[c]:
                    corrupted = True
                    break
                stack.pop()
            else:  # opening
                stack.append(c)

        if corrupted or not stack:
            continue  # on ignore les lignes corrompues et celles déjà complètes

        # score "autocomplete" à partir des opens restants
        total = 0
        while stack:
            open_c = stack.pop()
            print(stack)
            total = total * 5 + open_to_points[open_c]

        scores.append(total)

    scores.sort()
    print(scores[len(scores) // 2])

