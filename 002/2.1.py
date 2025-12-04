#!/usr/bin/env python3

import sys
args = sys.argv[1]
data = []
sum = 0
with open(args) as f:
    data = f.read().split(",")
for line in data:
    therange = line.split("-")
    for number in range(int(therange[0]), int(therange[1]) + 1):
        number = str(number)
        if len(number) % 2 == 1:
            pass
        elif number[:len(number) // 2] != number[(len(number) // 2):]:
            pass
        else:
            sum += int(number)
print(sum)
