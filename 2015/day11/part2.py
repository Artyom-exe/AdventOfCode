def has_straight(password):
  for i in range(len(password) - 2):
    if password[i+1] == chr(ord(password[i]) + 1) and password[i+2] == chr(ord(password[i]) + 2):
      return True
  return False

def has_no_forbidden_letters(password):
  forbidden_letters = ['i', 'l', 'o']
  for letter in password:
    if letter in forbidden_letters:
      return False
  return True

def has_two_pairs_of_letters(password):
  pairs = 0
  letters_of_pairs = []
  i = 0
  while i < len(password) - 1:
    if password[i] == password[i+1] and password[i] not in letters_of_pairs:
      pairs += 1
      letters_of_pairs.append(password[i])
      i = i+2
    else:
      i += 1

    if pairs == 2:
      return True

  return False

password = []
is_valid = False
occur = 0

with open("input.txt") as f:
  for line in f:
    line = line.strip()
    for c in line:
      password.append(c)

i = len(password) - 1

while not is_valid:
  if has_straight(password) and has_no_forbidden_letters(password) and has_two_pairs_of_letters(password):
    occur += 1
    if occur == 2:
      is_valid = True
      print("".join(password))

  while i >= 0 and password[i] == 'z':
    password[i] = 'a'
    i-= 1

  if i >= 0:
    password[i] = chr(ord(password[i]) + 1)

  i = len(password) - 1


# CLAUDE'S SOLUTION

# def has_straight(password):
#     return any(
#         ord(password[i]) + 1 == ord(password[i + 1])
#         and ord(password[i]) + 2 == ord(password[i + 2])
#         for i in range(len(password) - 2)
#     )

# def has_no_forbidden_letters(password):
#     return not any(c in "iol" for c in password)

# def has_two_pairs(password):
#     pairs = {password[i] for i in range(len(password) - 1) if password[i] == password[i + 1]}
#     return len(pairs) >= 2

# def increment(password):
#     chars = list(password)
#     i = len(chars) - 1
#     while i >= 0 and chars[i] == 'z':
#         chars[i] = 'a'
#         i -= 1
#     if i >= 0:
#         chars[i] = chr(ord(chars[i]) + 1)
#     return "".join(chars)

# with open("input.txt") as f:
#     password = f.readline().strip()

# while not (has_straight(password) and has_no_forbidden_letters(password) and has_two_pairs(password)):
#     password = increment(password)

# password = increment(password)
# while not (has_straight(password) and has_no_forbidden_letters(password) and has_two_pairs(password)):
#     password = increment(password)

# print(password)
