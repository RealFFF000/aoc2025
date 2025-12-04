#!/usr/bin/env python3

import sys
args = sys.argv[1]
data = []
sum = 0

def divisorss(x):
    divisors = []
    for n in range(1, (x // 2) + 1):
        if x % n == 0:
            divisors.append(n)
    return divisors

with open(args) as f:
    data = f.read().split(",")
for line in data:
    therange = line.split("-")
    for number in range(int(therange[0]), int(therange[1]) + 1):
        number = str(number)
        divisors = divisorss(len(number))
        legal = True
        for d in divisors:
            if number[:d] * (len(number) // d) == number:
                legal = False
        if not legal:
            sum += int(number)
print(sum)
