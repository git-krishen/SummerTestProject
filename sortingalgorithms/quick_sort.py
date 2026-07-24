"""
Merge Sort. Time complexity O(n^2).

Arguments:
    arr: Unsorted array.

Returns:
    Sorted array.
"""
def quick_sort(arr):
    temp = arr.copy()
    quick_sort(temp, 0, len(temp)-1)
    return temp

def _quick_sort(arr, low, high):
    if (low < high):
        pivot = _partition(arr, low, high)
        _quick_sort(arr, low, pivot)
        _quick_sort(arr, pivot+1, high)

def _partition(arr, low, high):
    pivot = arr[(high + low)//2]
    i = low
    j = high
    while True:
        while arr[i] < pivot:
            i += 1
        while arr[j] > pivot:
            j -= 1
        if i >= j:
            return j
        arr[i], arr[j] = arr[j], arr[i]