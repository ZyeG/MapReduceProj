## Project Overview

This project implements and analyzes distributed data processing algorithms using the Hadoop MapReduce framework. The work is divided into three main components: basic text processing, machine learning clustering, and algorithmic optimization.

**Distributed Line Counting (MapReduce Basics):** 
* Implemented a foundational MapReduce job to process and count lines in a large text dataset (`shakespeare.txt`).

* Conducted a comprehensive performance analysis testing different configurations of mappers and reducers, and applied optimization strategies to reduce network communication overhead.

**K-Means Clustering implementation:** 
*Developed a distributed K-Means clustering algorithm from scratch to process a custom dataset (`data_points.txt`).

* Experimented with different cluster sizes (k=5 and k=9), analyzing computation time, iterations required for convergence, and resulting cluster centroids.


* Evaluated algorithm scalability, the impact of dataset distribution, and the effects of varying distance metrics (e.g., Euclidean vs. Manhattan) on the final cluster quality.



**Canopy Clustering Optimization:** * Integrated Canopy Clustering as a pre-processing step for the K-Means algorithm.


* Optimized the clustering pipeline by using the canopy stage to reduce the total number of expensive distance comparisons required during the standard K-Means phase.


* Benchmarked the runtime and cluster quality of the standard K-Means algorithm against the Canopy-optimized version to demonstrate efficiency gains.

## Scripts & I/O for each task
### prereq
- venv for py script (needed for Kmeans and canopy)
requirements: numpy matplotlib
- hadoop installation

### LineCount
run instructions: cd into /LineCount, `python3 driver.py`

driver.py: entry point, run job in hadoop

mapper.py outputs
```
line 1
line 1
...
```
reduer.py outputs
```
line <total_number_of_lines>
```

output files:
- linecount_output.txt: contains #lines and execution time
### LineCoutOpt
updated mapper.py with combiner

run instructions: cd into /LineCountOpt, `python3 driver.py`

### KMeans
run instructions: cd into /Kmeans, `python3 driver.py <k> <max_iter>"`

driver.py: entry point, see comments in driver.py for run instructions
- run hadoop job in a loop
- convergence criteria: check at the end of each iteration (change in centroids, if any one centroid changes in distance > 1e-1, continue loop) OR max iter={max_iter}

mapper.py outputs
```
0	1.0,2.0
0	2.0,3.0
1	5.0,6.0
1	6.0,7.0
...
```

reduer.py output
```
1.5,2.5
5.5,6.5
...
```


output files: 
- kmeans_result_{k}_{i+1}/{max_iter} iter.txt: contains final centroids, and converge time
- kmeans_plot_k={k}_{i+1}/{max_iter} iter.png: visualize all data points colored by their assigned cluster (based on nearest centroid), with centroids marked using cross symbols.

### Canopy_KMeans 
run instructions:
- `cd canopy`
- `python3 canopy.py <data_file> <k>`
- `python3 driver.py <k> <max_iter>"`

Kmeans with canopy preprocessing

first find canopies, then get each data point's canopies, saved to `canopy_membership.txt`

update mapper.py from KMeans, to only compute distances between points
that share at least 1 canopy in common

same reducer.py and slightly modified driver.py (output file names)

first run canopy.py, then driver.py. see comments in each .py file for run instructions. 

output files: 
kmeans_plot_k{}.png, kmeans_result_{}.txt


