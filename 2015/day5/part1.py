vowels = "aeiou"
strings_ban = ['ab', 'cd', 'pq', 'xy']

total_strings = 0

with open("input.txt", "r") as f:
  for line in f:
    line = line.strip()
    nbr_vowel = 0
    twice = False
    string_ok = True

    for c in line:
      if c in vowels:
          nbr_vowel += 1
    for i in range(len(line) - 1):
      if line[i] == line[i+1]:
        twice = True
    for c in strings_ban:
      if c in line:
        string_ok = False

    if nbr_vowel >= 3 and string_ok and twice:
      total_strings += 1
  
  print(total_strings)


  # SOLUTION CLAUDE 

  vowels = "aeiou"
banned = ["ab", "cd", "pq", "xy"]

nice_count = 0

# with open("input.txt", "r") as f:
#     for line in f:
#         line = line.strip()

#         enough_vowels = sum(1 for c in line if c in vowels) >= 3
#         has_double = any(line[i] == line[i+1] for i in range(len(line) - 1))
#         has_banned = any(b in line for b in banned)

#         if enough_vowels and has_double and not has_banned:
#             nice_count += 1

# print(nice_count)