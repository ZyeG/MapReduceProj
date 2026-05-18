#!/usr/bin/env python
import sys

def calculateNewCentroids():
    current_cluster = None
    sum_x = 0.0
    sum_y = 0.0
    count = 0

    for line in sys.stdin:
        cluster_id, coord = line.strip().split('\t')
        x_str, y_str = coord.split(',')
        x = float(x_str)
        y = float(y_str)

        if current_cluster is None:
            current_cluster = cluster_id
        
        # assign to cluster
        if cluster_id != current_cluster:
            # start new cluster, since points are sorted by clusterID, so first all 0 cluster points, then all 1, ...
            avg_x = sum_x / count
            avg_y = sum_y / count
            print(f"{current_cluster}\t{avg_x},{avg_y}")
            current_cluster = cluster_id
            sum_x = x
            sum_y = y
            count = 1
        else:
            sum_x += x
            sum_y += y
            count += 1

    # compute center
    if count > 0:
        avg_x = sum_x / count
        avg_y = sum_y / count
        print(f"{current_cluster}\t{avg_x},{avg_y}")

if __name__ == "__main__":
    calculateNewCentroids()