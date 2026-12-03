import math

INPUT_FILE = "Input/Day1"

tickers = {}
with open(INPUT_FILE) as f:
    data = f.readlines()
for num in data:
    num = int(num)
    tickers[num] = tickers.get(num, 0) + 1
tickers = sorted(tickers, key=tickers.get, reverse=True)
print(f"Part 1: {math.prod(tickers[:3])}")
print(f"Part 2: {math.prod(tickers[-3:])}")
