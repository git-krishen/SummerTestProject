"""
Merge Sort. Time complexity O(nlogn).

Arguments:
    arr: Unsorted array.

Returns:
    Sorted array.
"""
def merge_sort(arr):
    if len(arr) < 2:
        return arr
    mid = len(arr)//2
    left = arr[:mid]
    right = arr[mid:]
    lsorted = merge_sort(left)
    rsorted = merge_sort(right)
    return merge(lsorted, rsorted)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result += left[i:]
    result += right[j:]
    return result