"""
Bubble Sort. Time complexity O(n^2).

Arguments:
    arr: Unsorted array.

Returns:
    Sorted array.
"""
def bubble_sort(arr):
    test = arr.copy()
    for i in range(len(test)):
        swap = False
        for j in range(0, len(test)-i-1):
                if test[j] > test[j+1]:
                     test[j], test[j+1] = test[j+1], test[j]
                     swap = True
        if not swap:
            break
    return test