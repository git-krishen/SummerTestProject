"""
Insertion Sort. Time complexity O(n^2).

Arguments:
    arr: Unsorted array.

Returns:
    Sorted array.
"""
def insertion_sort(arr):
    temp = arr.copy()
    for i in range(1, len(temp)):
        curr = temp[i]
        j = i-1
        while j >= 0 and curr < temp[j]:
            temp[j+1] = temp[j]
            j -= 1
        temp[j+1] = curr
    return temp