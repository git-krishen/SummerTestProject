def insertion_sort(arr: list[int]) -> list[int]:
    """
    Insertion Sort. Time complexity O(n^2).

    Arguments:
        arr: Unsorted array.

    Returns:
        list[int]: Sorted array.
    """
    
    # Create a copy of the array to prevent modifying the original reference
    temp = arr.copy()
    for i in range(1, len(temp)):
        curr = temp[i]
        j = i-1
        # Propagate down the sorted portion, comparing the current element until it finds the correct spot
        while j >= 0 and curr < temp[j]:
            temp[j+1] = temp[j]
            j -= 1
        # Insert current element into correct place in the sorted portion for it to be sorted
        temp[j+1] = curr
    return temp