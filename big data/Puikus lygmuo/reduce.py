#!/usr/bin/env python

import sys

sys.stdin = open("smapout.txt","r")
sys.stdout = open("redout.txt","w")

current_word = None
current_count = 0
current_clients = 0
word = None

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        word, values = line.split('\t', 1)
        count, clients = values.split(',', 1)
        count = int(float(count))
        clients = int(float(clients))
    except ValueError:
        continue

    if current_word == word:
        current_count += count
        current_clients += clients
    else:
        if current_word != None:
            print('%s\t%s\t%s' % (current_word, current_count, current_clients))
        current_count = count
        current_clients = clients
        current_word = word

if current_word == word:
    print('%s\t%s\t%s' % (current_word, current_count, current_clients))