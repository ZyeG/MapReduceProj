#!/usr/bin/env python
"""mapper.py"""

import sys
from math import sqrt

# get initial centroids from a txt file and add them in an array
def getCentroids(filepath="centroids.txt"):
    '''
    Mapper function:
        load in coordinates, Centroid, 
        Calculate the distances from each sample to each centroid point
        output relabeled cluster ID as key, Coordinates as value.
    
    '''
    centroids = []
    with open(filepath, 'r') as f:
        for line in f:
            parts = line.strip().split('\t')
            _, coord = parts
            x, y = map(float, coord.strip().split(','))
            centroids.append((x, y))
    return centroids

# create clusters based on initial centroids
def createClusters(centroids):
    for line in sys.stdin:
        x, y = map(float, line.strip().split(','))

        min_dist = float('inf')
        closest_idx = -1

        for i, (cx, cy) in enumerate(centroids):
            dist = sqrt((x - cx)**2 + (y - cy)**2)
            if dist < min_dist:
                min_dist = dist
                closest_idx = i

        print(f"{closest_idx}\t{x},{y}")


if __name__ == "__main__":
    centroids = getCentroids()
    createClusters(centroids)