import random
import time

from sortingalgorithms.insertion_sort import insertion_sort
from sortingalgorithms.merge_sort import merge_sort
from sortingalgorithms.quick_sort import quick_sort
from sortingalgorithms.bubble_sort import bubble_sort
from sortingalgorithms.tim_sort import tim_sort

class SortTestHarness:
    reverse_sorted_arr = list(reversed(list(range(100000))))

    def __init__(self, *sort_funcs):
        self.sort_funcs = sort_funcs
        self.random_arr = [random.randint(-(2**31), (2**31)-1) for _ in range(100000)]
        self.part_random_arr = [random.randint(-(2**31), (2**31)-1) for _ in range(50000)] + list(range(50000,100000))

    def compare_all(self):
        results = []
        for sort_func in self.sort_funcs:
            results.append(self.run_tests(sort_func))
        return results
        

    def run_tests(self, sort_func):
        random_test_result = ""
        part_random_test_result = ""
        reverse_sorted_test_result = ""
        output = ""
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
        return {
            "Sort Type": sort_func.__name__,
            "Random": str(float(random_test_result)/1e9),
            "Part Random": str(float(part_random_test_result)/1e9),
            "Reverse Sorted": str(float(reverse_sorted_test_result)/1e9),
            "Average": str((float(random_test_result)+float(part_random_test_result)+float(reverse_sorted_test_result))/3e9)
        }

    def run_test(self, sort_func, test_arr):
        print("Running test")
        try:
            expected = sorted(test_arr)
            start = time.perf_counter_ns()
            result = sort_func(test_arr)
            elapsed = time.perf_counter_ns() - start
            return str(elapsed)
        except AssertionError as e:
            return "Failed to properly sort array."
        except Exception as e:
            return f"An unexpected error occurred: {e}"

if __name__ == "__main__":
    tester = SortTestHarness(
        bubble_sort,
        insertion_sort,
        merge_sort,
        quick_sort,
        tim_sort
    )
    final_results = tester.compare_all()
    sorted_results = sorted(
        final_results,
        key=lambda entry: float(entry["Average"]),
    )
    print(f"{"" :^20}|{"Random" : ^20}|{"Part Random" : ^20}|{"Reverse Sorted" : ^20}|{"Average" : ^20}|")
    for entry in sorted_results:
        try:
            print(f"{entry["Sort Type"] : ^20}|{float(entry["Random"]) : ^20.3f}|{float(entry["Part Random"]) : ^20.3f}|{float(entry["Reverse Sorted"]) : ^20.3f}|{float(entry["Average"]) : ^20.3f}|")
        except ValueError as e:
            print(f"{entry["Sort Type"] : <20} {entry["Random"] : <20} {entry["Part Random"] : <20} {entry["Reverse Sorted"] : <20} {entry["Average"] : <20}")