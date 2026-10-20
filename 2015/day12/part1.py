with open("input.txt") as f:
    json = f.readline().strip()

digits = []
i = 0

while i < len(json):
    if json[i].isdigit():
        new_digit = ""
        if i > 0 and json[i - 1] == "-":
            new_digit += json[i - 1]
        while json[i].isdigit():
            new_digit += json[i]
            i += 1
        digits.append(int(new_digit))
    else:
        i += 1

print(sum(digits))

# CLAUDE'S SOLUTION
# import re
#
# with open('input.txt') as f:
#     json = f.readline().strip()
#
# numbers = re.findall(r'-?\d+', json)
# print(sum(int(n) for n in numbers))
