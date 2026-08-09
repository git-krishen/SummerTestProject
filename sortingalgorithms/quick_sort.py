def quick_sort(arr: list[int]) -> list[int]:
    """
    Hoare Partition Quick Sort. Time complexity O(nlogn).

    Arguments:
        arr: Unsorted array.

    Returns:
        list[int]: Sorted array.
    """

    # Create a copy of the array to prevent modifying the original reference
    temp = arr.copy()
    _quick_sort(temp, 0, len(temp)-1)
    return temp

def _quick_sort(arr: list[int], low: int, high: int) -> list[int]:
    """
    Internal Hoare Partition Quick Sort implementation that requires a lower and high bound.

    Arguments:
        arr: Unsorted array.
        low: The lower bound for the range quick sort should operate on.
        high: The upper bound for the range quick sort should operate on.

    Returns:
        list[int]: Sorted array.
    """

    if low < high:
        # Partition the array using the hoare partition, returning the pivot index
        pivot_idx = _partition(arr, low, high)
        # Recursively execute quick sort on the array segments left and right of the pivot
        _quick_sort(arr, low, pivot_idx)
        _quick_sort(arr, pivot_idx+1, high)

def _partition(arr: list[int], low: int, high: int) -> int:
    """
    Partition operation using Hoare's partition method to ensure smaller numbers are left of the pivot and larger numbers are right of it.

    Arguments:
        arr: Unsorted array.
        low: Lower bound of portion to be partitioned.
        high: Upper bound of portion to be partitioned.

    Returns:
        int: The index of the chosen pivot mapped back to the initial array.
    """

    # Pick an arbitrary pivot
    pivot = arr[(high + low)//2]
    i = low-1
    j = high+1
    # Use two pointers to scan for any elements in the incorrect place on either side of the pivot
    while True:
        # Scan rightward for elements greater than the pivot
        while True:
            i += 1
            if arr[i] >= pivot:
                break    
        # Scan leftward for elements less than the pivot
        while True:
            j -= 1
            if arr[j] <= pivot:
                break    
        # If the pointers have crossed, stop.
        if i >= j:
            return j
        # Swap the elements each pointer is at, so both are at the correct side of the pivot
        arr[i], arr[j] = arr[j], arr[i]