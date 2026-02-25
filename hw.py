def count_occurrences(arr):
    counts = {}
    for item in arr:
        counts[item] = counts.get(item, 0) + 1
    
    sumi = 0
    for i in counts.values():
        if i > 1:
            sumi += i - 1
    return sumi
