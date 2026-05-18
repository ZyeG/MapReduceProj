#!/usr/bin/env python3

# Adds local aggregation, s.t. only emits once, which helps with network load, 
# but adds CPU and memory usage to the mapper.
# local mode, no network overhead, so benefit negligible. cost overweigh benefit
import sys

count = 0

for line in sys.stdin:
    count += 1

print("line", count)