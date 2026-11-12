import json 
from pathlib import Path 

def load_results(path): 
    try:
        with open(Path(path)) as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print("Something went wrong when opening file")
        return None


def count_by_status(results): 
    counts = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return counts

def failed_names(results): 
    names = []
    for r in results:
        if r["status"] == "failed":
            names.append(r["name"])
    return names

def slowest(results): 
    slowest_test = None
    for r in results:
        if slowest_test is None or r["duration"] > slowest_test["duration"]:
            slowest_test = r
    return slowest_test

