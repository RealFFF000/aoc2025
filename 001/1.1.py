#!/usr/bin/env python3

import sys
args = sys.argv[1]
data = []
with open(args) as f:
    data = f.read().split()
total = 0
pointer = 50
for line in data:
    if line[0] == "R":
        pointer += int(line[1:])
    else:
        pointer -= int(line[1:])
    if pointer % 100 == 0:
        total += 1
print(total)
