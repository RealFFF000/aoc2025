#!/usr/bin/env python3

import sys
args = sys.argv[1]
data = []
with open(args) as f:
    data = f.read().split()
total = 0
pointer = 50
for line in data:
    number = int(line[1:])
    direction = line[0]
    if number > 100:
        total += number // 100
        number %= 100
    edgecase = (pointer == 0)
    if direction == "R":
        pointer += number
    else:
        pointer -= number
    if pointer >= 100 or (not edgecase and pointer <= 0):
        total += 1
    pointer %= 100
#    print(pointer, total)
print(total)
