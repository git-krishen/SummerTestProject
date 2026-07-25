from sortingalgorithms.insertion_sort import insertion_sort
from sortingalgorithms.merge_sort import merge

"""
Tim Sort. Time complexity O(nlogn).

Arguments:
    arr: Unsorted array.

Returns:
    Sorted array.
"""
def tim_sort(arr):
    temp = arr.copy()
    min_run = get_min_run(len(temp))
    runs = []
    i = 0
    while i < len(temp):
        run_end = find_run(temp, i)
        if run_end-i < min_run:
            end = min(i + min_run, len(temp))
            temp[i:end] = insertion_sort(temp[i:end])
            run_end = end
        runs.append((i, run_end))
        i = run_end
        while len(runs) > 1:
            lower1, upper1 = runs[-2]
            lower2, upper2 = runs[-1]
            len1, len2 = upper1 - lower1, upper2 - lower2
            if len1 <= len2:
                merged = merge(temp[lower1:upper1],temp[upper1:upper2])
                temp[lower1:upper2] = merged
                runs.pop()
                runs[-1] = (lower1, upper2)
            else:
                break
    while len(runs) > 1:
        lower1, upper1 = runs[-2]
        lower2, upper2 = runs[-1]
        merged = merge(temp[lower1:upper1],temp[upper1:upper2])
        temp[lower1:upper2] = merged
        runs.pop()
        runs[-1] = (lower1, upper2)
    return temp

def get_min_run(n):
    r = 0
    while n >= 64:
        r |= n & 1
        n >>= 1
    return n + r

def find_run(arr, start):
    end = start + 1
    if end == len(arr): return end
    if arr[end] < arr[start]:
        while end < len(arr) and arr[end] < arr[end - 1]:
            end += 1
        arr[start:end] = reversed(arr[start:end])
    else:
        while end < len(arr) and arr[end] >= arr[end - 1]:
            end += 1
    return end