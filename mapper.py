#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) > 1:
        emotion = row[-1].strip()
        print(f"{emotion}\t1")