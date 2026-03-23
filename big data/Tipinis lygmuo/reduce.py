#!/usr/bin/env python

import sys

sys.stdin = open("smapout.txt","r")
sys.stdout = open("redout.txt","w")

current_word = None
current_count = 0
current_weight = 0.0
current_zones = {}
word = None

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        word, values = line.split('\t', 1)
        count, weight, zona = values.split(',', 2)
        count = int(float(count))
        weight = float(weight)
    except ValueError:
        continue

    if current_word == word:
        current_count += count
        current_weight += weight
        if zona in current_zones:
            current_zones[zona] += 1
        else:
            current_zones[zona] = 1
    else:
        if current_word != None:
            zonos = ""
            for z in current_zones:
                zonos += z + ":" + str(current_zones[z]) + " "
            print('%s\t%s\t%s\t%s' % (current_word, current_count, current_weight, zonos.strip()))

        current_count = count
        current_weight = weight
        current_word = word
        current_zones = {}
        current_zones[zona] = 1

if current_word == word:
    zonos = ""
    for z in current_zones:
        zonos += z + ":" + str(current_zones[z]) + " "
    print('%s\t%s\t%s\t%s' % (current_word, current_count, current_weight, zonos.strip()))