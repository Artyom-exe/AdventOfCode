lights_on = set()

with open("input.txt", "r") as f:
  for line in f:
    line = line.strip().split()

    if len(line) == 5:
      del line[0]

    x = line[1].split(',')[0]
    y = line[1].split(',')[1]
    start = (int(x), int(y))

    rx = line[3].split(',')[0]
    ry = line[3].split(',')[1]
    end = (int(rx), int(ry))

    

      
    print(start, end)