def merge_sort(arr: list[int]) -> list[int]:
    """
    Merge Sort. Time complexity O(nlogn).

    Arguments:
        arr: Unsorted array.

    Returns:
        list[int]: Sorted array.
    """

    # An array of length 0 or 1 is already sorted by definition
    if len(arr) < 2:
        return arr

    # Break array along middle into two halves
    mid = len(arr)//2
    left = arr[:mid]
    right = arr[mid:]
    # Recursively execute merge sort on each side 
    lsorted = merge_sort(left)
    rsorted = merge_sort(right)
    # Merge together sorted blocks
    return merge(lsorted, rsorted)

def merge(left: list[int], right: list[int]) -> list[int]:
    """
    Merge operation. Takes two sorted arrays and merges them into one sorted array.

    Arguments:
        left: First sorted array.
        right: Second sorted array.

    Returns:
        list[int]: Sorted array of all elements of both input arrays.
    """

    result = []
    i = j = 0
    # Use two pointer approach to insert next sorted element until end of one of the arrays is reached
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Insert the remainder of whatever array was not fully traversed, as it must be strictly greater than what is currently in result
    result += left[i:]
    result += right[j:]
    return result