import random
import time
from collections.abc import Callable

from sortingalgorithms.insertion_sort import insertion_sort
from sortingalgorithms.merge_sort import merge_sort
from sortingalgorithms.quick_sort import quick_sort
from sortingalgorithms.bubble_sort import bubble_sort
from sortingalgorithms.tim_sort import tim_sort

class SortTestHarness:
    """
    Testing harness to compare different sorting algorithms in their speed at sorting several different test arrays of various structure.

    Arguments:
        sort_funcs: Each sorting function to be tested. Must take in an integer list and return a sorted version of the same list.
    """


    def __init__(self, *sort_funcs: Callable[[list[int]], list[int]], test_arr_size=100000):
        self.test_arr_length = test_arr_size
        self.sort_funcs = sort_funcs
        # Create test arrays
        self.random_arr = [random.randint(-(2**31), (2**31)-1) for _ in range(self.test_arr_length)]
        self.part_random_arr = [random.randint(-(2**31), (2**31)-1) for _ in range(self.test_arr_length//2)] + list(range(self.test_arr_length//2,self.test_arr_length))
        self.reverse_sorted_arr = list(reversed(list(range(self.test_arr_length))))

    def compare_all(self):
        """
        Compares all sorting functions input into the harness.

        Returns:
            list[dict[str, str]]: List of results from each tested sorting function. Each result is a dictionary with the following keys: 
                * "Sort Type", corresponding to the sorting algorithm's name.
                * "Random", corresponding to the sorting algorithm's performance on a randomized array.
                * "Part Random", corresponding to the sorting algorithm's performance on a half-sorted half randomized array.
                * "Reverse Sorted", corresponding to the sorting algorithm's performance on a reverse-sorted array.
                * "Average", corresponding to the average of all three performances.

        """

        results = []
        # Aggregate test results for each sorting algorithm into a list
        for sort_func in self.sort_funcs:
            results.append(self.run_tests(sort_func))
        return results
        

    def run_tests(self, sort_func) -> dict[str, str]:
        """
        Runs the given sorting algorithm on all test arrays.
    
        Arguments:
            sort_func: The sorting function to be tested.
    
        Returns:
            dict[str, str]: The results from all tests. Each result is a dictionary with the following keys: 
                * "Sort Type", corresponding to the sorting algorithm's name.
                * "Random", corresponding to the sorting algorithm's performance on a randomized array.
                * "Part Random", corresponding to the sorting algorithm's performance on a half-sorted half randomized array.
                * "Reverse Sorted", corresponding to the sorting algorithm's performance on a reverse-sorted array.
                * "Average", corresponding to the average of all three performances.
        """
        
        random_test_result = ""
        part_random_test_result = ""
        reverse_sorted_test_result = ""
        output = ""
        # Get the results for each type of array, storing any errors if they occur
        try:
            output = self.run_test(sort_func, self.random_arr)
            random_test_result = str(float(output))
        except ValueError:
            random_test_result = output
        try:
            output = self.run_test(sort_func, self.part_random_arr)
            part_random_test_result = str(float(output))
        except ValueError:
            part_random_test_result = output
        try:
            output = self.run_test(sort_func, self.reverse_sorted_arr)
            reverse_sorted_test_result = str(float(output))
        except ValueError:
            reverse_sorted_test_result = output
        # Return all results as a dictionary. If there is an error, return the raw error in the results for debugging purposes.
        try:
            return {
                "Sort Type": sort_func.__name__,
                "Random": str(float(random_test_result)/1e9),
                "Part Random": str(float(part_random_test_result)/1e9),
                "Reverse Sorted": str(float(reverse_sorted_test_result)/1e9),
                "Average": str((float(random_test_result)+float(part_random_test_result)+float(reverse_sorted_test_result))/3e9)
            }
        except AssertionError as e:
            return {
                "Sort Type": sort_func.__name__,
                "Random": random_test_result,
                "Part Random": part_random_test_result,
                "Reverse Sorted": reverse_sorted_test_result,
                "Average": "Average cannot be computed due to error."
            }

    def run_test(self, sort_func, test_arr) -> str:
        """
        Runs the given sorting algorithm on a given test array.
    
        Arguments:
            sort_func: The sorting function to be tested.
            test_arr: The test array for the sorting function to sort.
    
        Returns:
            str: The amount of time it took for the sorting algorithm to sort the test array in nanoseconds, or an error message if applicable.
        """

        print(f"Test initiated on {sort_func.__name__}")
        try:
            # Time how long the sort takes to execute down to the nanosecond
            expected = sorted(test_arr)
            start = time.perf_counter_ns()
            result = sort_func(test_arr)
            elapsed = time.perf_counter_ns() - start
            print(f"{sort_func.__name__} successfully sorted test array.")
            return str(elapsed)
        # Return an error message if the sorting function incorrectly sorted the test array.
        except AssertionError as e:
            print(f"{sort_func.__name__} incorrectly sorted test array.")
            return "Array incorrectly sorted."
        # Handle any other potential errors during the sorting.
        except Exception as e:
            print(f"{sort_func.__name__} threw an error while sorting.")
            return f"An unexpected error occurred: {e}"

if __name__ == "__main__":
    tester = SortTestHarness(
        bubble_sort,
        insertion_sort,
        merge_sort,
        quick_sort,
        tim_sort,
    )
    # Test all sorting functions
    final_results = tester.compare_all()
    # Sort the results by the average of their performances on all test cases
    sorted_results = sorted(
        final_results,
        key=lambda entry: float(entry["Average"]),
    )
    # Print the results as a structured table
    print(f"{"" :^20}|{"Random" : ^20}|{"Part Random" : ^20}|{"Reverse Sorted" : ^20}|{"Average" : ^20}|")
    for entry in sorted_results:
        try:
            print(f"{entry["Sort Type"] : ^20}|{float(entry["Random"]) : ^20.3f}|{float(entry["Part Random"]) : ^20.3f}|{float(entry["Reverse Sorted"]) : ^20.3f}|{float(entry["Average"]) : ^20.3f}|")
        except ValueError as e:
            print(f"{entry["Sort Type"] : <20} {entry["Random"] : <20} {entry["Part Random"] : <20} {entry["Reverse Sorted"] : <20} {entry["Average"] : <20}")