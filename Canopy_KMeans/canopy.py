import numpy as np
import random
import itertools
import time

def manhattan(p1, p2):
    return np.sum(np.abs(np.array(p1) - np.array(p2)))

def read_data(file_path):
    data = []
    with open(file_path, 'r') as f:
        for idx, line in enumerate(f):
            x, y = map(float, line.strip().split(','))
            data.append((idx, (x, y)))  # (ID, coordinates)
    return data

def build_canopies(data, T1, T2):
    remaining = data[:]
    canopies = [] # list of sets 

    while remaining:
        center_id, center = random.choice(remaining)
        canopy = set() # a new canopy set
        new_remaining = []

        canopy.add(center_id) # add current to canopy

        for pid, point in remaining:
            dist = manhattan(center, point)
            # if dist<T2: #rm from remaining 
            #     canopy.add(pid) # belong to canopy
            #     continue
            # if dist >= T2 and dist <= T1:
            #     canopy.add(pid) # belongs to this canopy
            # new_remaining.append((pid, point)) # unless <T2, stay in remaining 
            if dist < T2:
                canopy.add(pid)  # Definitely in the canopy
                continue  # remove from remaining
            elif dist <= T1:
                canopy.add(pid)  # Soft member, still in remaining
                new_remaining.append((pid, point))
            else:
                new_remaining.append((pid, point))  # Not in canopy

        canopies.append(canopy)
        remaining = new_remaining

    return canopies

def build_canopy_membership(canopies, output_file="canopy_membership.txt"):
    membership = {}  # dict: int -> set of canopy IDs

    for cid, canopy in enumerate(canopies):
        for pid in canopy:
            if pid not in membership:
                membership[pid] = set()
            membership[pid].add(cid)

    # Write membership to file
    with open(output_file, "w") as f:
        for pid in sorted(membership):  # sort for consistency
            canopy_ids = ",".join(map(str, sorted(membership[pid])))
            f.write(f"{pid}\t{canopy_ids}\n")
    
    overlap_counts = [len(cids) for cids in membership.values()]
    max_overlap = max(overlap_counts)
    print(f"Max number of canopies a point belongs to: {max_overlap}")

    return membership

# ==== Main ====
if __name__ == "__main__":
    start_time = time.time()
    file_path = "data_points.txt"
    data = read_data(file_path)

    # T1, T2 = estimate_thresholds(data)
    T1 = 20
    T2 = 10
    print(f"Estimated T1 (loose): {T1:.2f}")
    print(f"Estimated T2 (tight): {T2:.2f}\n")

    canopies = build_canopies(data, T1, T2)
    membership = build_canopy_membership(canopies)

    print(f"Total canopies created: {len(canopies)}\n")
    
    end_time = time.time()
    print(f"Canopy clustering completed in {end_time - start_time:.2f} seconds.")  