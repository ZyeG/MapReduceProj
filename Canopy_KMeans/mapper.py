#!/usr/bin/env python
"""mapper.py"""

import sys
from math import sqrt

# get initial centroids from a txt file and add them in an array
def getCentroids(filepath="centroids.txt"):
    centroids = []
    with open(filepath, 'r') as f:
        for line in f:
            parts = line.strip().split('\t')
            _, coord = parts
            x, y = map(float, coord.strip().split(','))
            centroids.append((x, y))
    return centroids

def read_membership(filepath="canopy_membership.txt"):
    """
    Reads a canopy membership file of format:
        point_id<TAB>canopy_id1,canopy_id2,...
    Returns a dictionary: point_id (int) -> set of canopy_ids (int)
    """
    membership = {}
    with open(filepath, 'r') as f:
        for line in f:
            pid_str, canopy_str = line.strip().split('\t')
            pid = int(pid_str)
            canopy_ids = set(map(int, canopy_str.split(',')))
            membership[pid] = canopy_ids
    return membership

# create clusters based on initial centroids
# def createClusters(centroids):
#     for line in sys.stdin:
#         x, y = map(float, line.strip().split(','))

#         min_dist = float('inf')
#         closest_idx = -1

#         for i, (cx, cy) in enumerate(centroids):
#             dist = sqrt((x - cx)**2 + (y - cy)**2)
#             if dist < min_dist:
#                 min_dist = dist
#                 closest_idx = i

#         print(f"{closest_idx}\t{x},{y}")

def createClusters(centroids, membership):
    for idx, line in enumerate(sys.stdin):
        x, y = map(float, line.strip().split(','))
        my_canopies = membership.get(idx, set())

        min_dist = float('inf')
        closest_idx = -1

        for i, (cx, cy) in enumerate(centroids):
            if my_canopies & membership.get(i, set()):  # check shared canopy
                dist = sqrt((x - cx) ** 2 + (y - cy) ** 2)
                if dist < min_dist:
                    min_dist = dist
                    closest_idx = i
        
        # in case, a data point share no common canopy with any centers 
        if closest_idx == -1:
            
            for i, (cx, cy) in enumerate(centroids):
                dist = sqrt((x - cx) ** 2 + (y - cy) ** 2)
                if dist < min_dist:
                    min_dist = dist
                    closest_idx = i

        print(f"{closest_idx}\t{x},{y}")
            

if __name__ == "__main__":
    centroids = getCentroids()
    membership = read_membership()
    createClusters(centroids, membership)