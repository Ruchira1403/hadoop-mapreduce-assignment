#!/usr/bin/env python3
import sys

current_emotion = None
current_count = 0

for line in sys.stdin:
    emotion, count = line.strip().split("\t")
    count = int(count)

    if emotion == current_emotion:
        current_count += count
    else:
        if current_emotion:
            print(f"{current_emotion}\t{current_count}")
        current_emotion = emotion
        current_count = count

if current_emotion:
    print(f"{current_emotion}\t{current_count}")