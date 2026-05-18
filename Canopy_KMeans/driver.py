#!/usr/bin/env python3
# verify first with `cat data_points.txt |python3 mapper.py |sort |python3 reducer.py`
# python3 driver.py 5 20
# python3 driver.py 9 20

# assume data_points.txt exits in hdfs ~/a1/data_points.txt
import subprocess
import sys
import time
import shutil
import os
import random

from math import sqrt

# output a dict: 
# {
#   0: (x0, y0),
#   1: (x1, y1),
#   ...
# }
def load_centroids(path):
    centroids = {}
    with open(path, "r") as f:
        for line in f:
            cluster_id, coords = line.strip().split("\t")
            x, y = map(float, coords.split(","))
            centroids[int(cluster_id)] = (x, y)
    return centroids
            
def has_converged(file1, file2, tolerance=1e-1):
    old_centroids = load_centroids(file1)
    new_centroids = load_centroids(file2)

    for cid in old_centroids:
        x1, y1 = old_centroids[cid]
        x2, y2 = new_centroids[cid]
        dist = sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
        if dist > tolerance:
            return False
    return True
    
# parse args
if len(sys.argv) != 3:
    print("Usage: python3 driver.py <k> <max_iter>")
    sys.exit(1)

k = int(sys.argv[1])
max_iter = int(sys.argv[2])
input_file = "data_points.txt"
centroids_file = "centroids.txt"
hdfs_input = "/a1/data_points.txt"
hdfs_output_prefix = "/a1/outputCKMpy/"
hadoop_streaming_jar = "/opt/homebrew/Cellar/hadoop/3.4.1/libexec/share/hadoop/tools/lib/hadoop-streaming-3.4.1.jar"

# init centers: randomly choose k from input
with open(input_file, "r") as f:
    lines = f.readlines()

initial_centroids = random.sample(lines, k)
with open(centroids_file, "w") as f:
    for idx, line in enumerate(initial_centroids):
        x, y = map(str.strip, line.strip().split(","))
        f.write(f"{idx}\t{x},{y}\n")

# start kmeans iter
start = time.time()
for i in range(max_iter):
    print(f"\n=== Iteration {i+1} ===")
    output_dir = f"{hdfs_output_prefix}{i}"
    subprocess.run(f"hadoop fs -rm -r -f {output_dir}", shell=True)

    hadoop_cmd = f"""
    hadoop jar {hadoop_streaming_jar} \
        -file mapper.py \
        -file reducer.py \
        -file {centroids_file} \
        -mapper "python3 mapper.py" \
        -reducer "python3 reducer.py" \
        -input {hdfs_input} \
        -output {output_dir}
    """

    subprocess.run(hadoop_cmd, shell=True, check=True)

    # get new center to local
    subprocess.run(f"hadoop fs -getmerge {output_dir} new_centroids.txt", shell=True)

    # convergence check
    if has_converged(centroids_file, "new_centroids.txt"):
        print(f"Converged at iteration {i+1}")
        break

    # update center
    os.rename("new_centroids.txt", "centroids.txt")

end = time.time()

# results.txt
result_file = f"canopy_kmeans_result_{k}_{i+1}outof{max_iter} iter.txt"
with open(result_file, "w") as fout:
    fout.write(f"Canopy K-means completed in {end - start:.2f} seconds.\n")
    fout.write(f"Total iterations: {i+1}, Max iter: {max_iter}\n")
    fout.write("\nFinal centroids:\n")
    with open(centroids_file, "r") as fin:
        for line in fin:
            fout.write(line.strip() + "\n")
            
# ==================plot
import matplotlib.pyplot as plt
from math import sqrt

# Load final centroids
centroids = load_centroids(centroids_file)

# Load data points
points = []
with open(input_file, "r") as f:
    for line in f:
        x, y = map(float, line.strip().split(","))
        points.append((x, y))

# Assign points to nearest centroid
clusters = [[] for _ in range(len(centroids))]
for x, y in points:
    min_dist = float("inf")
    closest_idx = -1
    for idx, (cx, cy) in centroids.items():
        dist = sqrt((x - cx) ** 2 + (y - cy) ** 2)
        if dist < min_dist:
            min_dist = dist
            closest_idx = idx
    clusters[closest_idx].append((x, y))

# Plot
plt.figure(figsize=(10, 7))
colors = ['red', 'blue', 'green', 'orange', 'purple', 'cyan', 'magenta', 'brown', 'olive']

for idx, cluster in enumerate(clusters):
    cluster_x = [p[0] for p in cluster]
    cluster_y = [p[1] for p in cluster]
    plt.scatter(cluster_x, cluster_y, label=f"Cluster {idx}", color=colors[idx % len(colors)], alpha=0.6)

# Plot centers
center_x = [c[0] for c in centroids.values()]
center_y = [c[1] for c in centroids.values()]
plt.scatter(center_x, center_y, color='black', marker='X', s=200, label='Centers')

# Use f-string for k
plt.title(f"Final Canopy K-Means Clustering (K={k}, {i+1}/{max_iter} iter)")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save plot with k in filename
plot_path = f"canopy_kmeans_plot_k={k}_{i+1}outof{max_iter} iter.png"
plt.savefig(plot_path)