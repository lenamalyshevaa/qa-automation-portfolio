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

