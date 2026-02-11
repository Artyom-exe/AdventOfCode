with open("input.txt", "r") as f:
  current_sum = 0
  best_sum = 0

  for line in f:
    line = line.strip()
    if line.isdigit():
      num = int(line)
      current_sum += num
    else:
      best_sum = max(best_sum, current_sum)
      current_sum = 0
  print(best_sum)
      
