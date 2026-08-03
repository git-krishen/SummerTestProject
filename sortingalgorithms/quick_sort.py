"""
Hoare Partition Quick Sort. Time complexity O(nlogn).

Arguments:
    arr: Unsorted array.

Returns:
    Sorted array.
"""
def quick_sort(arr):
    temp = arr.copy()
    _quick_sort(temp, 0, len(temp)-1)
    return temp

def _quick_sort(arr, low, high):
    if low < high:
        pivot_idx = _partition(arr, low, high)
        _quick_sort(arr, low, pivot_idx)
        _quick_sort(arr, pivot_idx+1, high)

def _partition(arr, low, high):
    pivot = arr[(high + low)//2]
    i = low-1
    j = high+1
    while True:
        while True:
            i += 1
            if arr[i] >= pivot:
                break    
        while True:
            j -= 1
            if arr[j] <= pivot:
                break    
        if i >= j:
            return j
        arr[i], arr[j] = arr[j], arr[i]