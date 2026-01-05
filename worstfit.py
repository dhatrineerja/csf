pr = []
bl = []

pr.append({"size": 212, "name": "p1", "allocated": False})
pr.append({"size": 417, "name": "p2", "allocated": False})
pr.append({"size": 112, "name": "p3", "allocated": False})
pr.append({"size": 426, "name": "p4", "allocated": False})

bl.append({"size": 100, "name": "b1"})
bl.append({"size": 500, "name": "b2"})
bl.append({"size": 200, "name": "b3"})
bl.append({"size": 300, "name": "b4"})
bl.append({"size": 600, "name": "b5"})

print("File_no\tFile_size\tBlock_no\tBlock_size\tFragment")

for i, p in enumerate(pr, start=1):
    worst_idx = -1
    worst_size = -1
    for j, b in enumerate(bl, start=1):
        if b["size"] >= p["size"] and b["size"] > worst_size:
            worst_size = b["size"]
            worst_idx = j
    if worst_idx != -1:
        fragment = bl[worst_idx-1]["size"] - p["size"]
        print(f"{i}\t{p['size']}\t\t{worst_idx}\t\t{bl[worst_idx-1]['size']}\t\t{fragment}")
        bl[worst_idx-1]["size"] = fragment
    else:
        print(f"{i}\t{p['size']}\t\t0\t\t0\t\t0")
