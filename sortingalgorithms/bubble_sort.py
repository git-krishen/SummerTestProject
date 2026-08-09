def bubble_sort(arr: list[int]) -> list[int]:
    """
    Bubble Sort. Time complexity O(n^2).

    Arguments:
        arr: Unsorted array.

    Returns:
        list[int]: Sorted array.
    """

    # Create a copy of the array to prevent modifying the original reference
    test = arr.copy()
    for i in range(len(test)):
        swap = False
        for j in range(0, len(test)-i-1):
                # Swap the pair of elements if they aren't in correct order
                if test[j] > test[j+1]:
                     test[j], test[j+1] = test[j+1], test[j]
                     swap = True
        # If no element was swapped, the array must be sorted, so exit the loop
        if not swap:
            break
    return test