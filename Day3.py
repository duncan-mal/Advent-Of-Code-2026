INPUT_FILE = "Input/Day3"

p1, p2 = 0, 0
with open(INPUT_FILE) as f:
    d = [list(x.strip()) for x in f.readlines()]
for r in range(len(d)): #Row
    for c in range(len(d[r])): #Column
        if d[r][c] != "#": continue
        for p in range(len(d[r])): #Square Size
            p = p+1
            for j in range(len(d[r])): #Rotation Factor
                if c-j < 0 or c+p-j < 0:
                    break
                try:
                    if all(a == "#" for a in (
                            d[r][c], #Top Left
                            d[r+j][c+p], #Top Right
                            d[r+p][c-j], #Bottom Left
                            d[r+p+j][c+p-j] #Bottom Right
                    )):
                        if j == 0: p1 += 1
                        p2 += 1
                except IndexError:
                    continue
print(f"Part 1: {p1}")
print(f"Part 2: {p2}")