with open("input.txt", "r") as f:
    top1 = top2 = top3 = 0
    current_sum = 0

    for line in f:
        line = line.strip()
        if line.isdigit():
            current_sum += int(line)
        else:
            if current_sum > top1:
                top3 = top2
                top2 = top1
                top1 = current_sum
            elif current_sum > top2:
                top3 = top2
                top2 = current_sum
            elif current_sum > top3:
                top3 = current_sum

            current_sum = 0

    print(top1 + top2 + top3)

