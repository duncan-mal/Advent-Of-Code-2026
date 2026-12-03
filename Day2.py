INPUT_FILE = "Input/Day2"

distance = 0
current = 0
last = 0
with open(INPUT_FILE) as f:
    data = list(f.readline().strip())
for line in data:
    last = current
    current = "roygbv".index(line)
    distance += current-last if last < current else (6-last)+current
print(f"Part 1:{distance}")
print(f"Part 2:{len(data)*6-5}")


