from sortingalgorithms.insertion_sort import insertion_sort
from sortingalgorithms.merge_sort import merge

def tim_sort(arr: list[int]) -> list[int]:
    """
    Tim Sort. Time complexity O(nlogn).

    Arguments:
        arr: Unsorted array.

    Returns:
        list[int]: Sorted array.
    """

    # Create a copy of the array to prevent modifying the original reference
    temp = arr.copy()
    # Get estimate of best minimum run length for given-sized array
    min_run = _get_min_run(len(temp))
    runs = []
    i = 0
    while i < len(temp):
        # Find next run
        run_end = _find_run(temp, i)
        # Run insertion sort on the run, as it is highly efficient on small inputs
        if run_end-i < min_run:
            end = min(i + min_run, len(temp))
            temp[i:end] = insertion_sort(temp[i:end])
            run_end = end
        runs.append((i, run_end))
        i = run_end
        # Merge together the now sorted runs into a single sorted run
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
    # Finish merging the leftover run from the loop
    while len(runs) > 1:
        lower1, upper1 = runs[-2]
        lower2, upper2 = runs[-1]
        merged = merge(temp[lower1:upper1],temp[upper1:upper2])
        temp[lower1:upper2] = merged
        runs.pop()
        runs[-1] = (lower1, upper2)
    return temp

def _get_min_run(n: int) -> int:
    """
    Sets the minimum run size to between 32-64 depending on length, reducing merges while maintaining optimal insertion sort conditions.

    Arguments:
        n: The length of the array that will be sorted.

    Returns:
        int: The minimum run length for tim sort on this array.
    """

    r = 0
    while n >= 64:
        # If any bit dropped is 1, r will be set to 1
        r |= n & 1
        n >>= 1
    return n + r

def _find_run(arr: list[int], start: int) -> int:
    """
    Searches for sorted runs for insertion sort to be efficiently used upon.

    Arguments:
        arr: Unsorted array.
        start: The index from which to start searching for a run.

    Returns:
        int: The end index of the run starting at the given start index.
    """

    end = start + 1
    if end == len(arr): return end
    # Check for reverse sorted runs
    if arr[end] < arr[start]:
        while end < len(arr) and arr[end] < arr[end - 1]:
            end += 1
        # Turn reverse sorted run into sorted run in the array
        arr[start:end] = reversed(arr[start:end])
    # Check for sorted runs
    else:
        while end < len(arr) and arr[end] >= arr[end - 1]:
            end += 1
    return end