# Python Sorting Algorithms

A repository containing implementations of various sorting algorithms in Python, along with guidelines on how to choose and use Python's built-in sorting methods for practical problem-solving.

## Implemented Algorithms

This repository provides custom implementations for the following sorting algorithms:

*   **Bubble Sort** (`bubble_sort.py`): A simple comparison-based algorithm with $O(n^2)$ time complexity and $O(1)$ space complexity.
*   **Counting Sort** (`counting_sort.py`): A non-comparison integer sorting algorithm with $O(n + k)$ time complexity (where $k$ is the maximum value in the array) and $O(k)$ auxiliary space.
*   **Insertion Sort** (`insertion_sort.py`): A comparison-based sorting algorithm that builds the final sorted array one item at a time, with $O(n^2)$ time complexity and $O(1)$ space complexity.
*   **Merge Sort** (`merge_sort.py`): A divide-and-conquer algorithm with a stable $O(n \log n)$ time complexity and $O(n)$ space complexity.
*   **Quick Sort** (`quick_sort.py`): A divide-and-conquer algorithm with $O(n \log n)$ average-case time complexity ($O(n^2)$ worst-case) and $O(n)$ space complexity.
*   **Selection Sort** (`selection_sort.py`): A comparison-based in-place sorting algorithm with $O(n^2)$ time complexity and $O(1)$ space complexity.

---

## Practical Problem Solving: Python's Built-in Sorting

While implementing custom sorting algorithms is highly beneficial for educational purposes and understanding performance trade-offs, for solving actual coding problems and in real-world applications, we use Python's highly optimized, built-in sorting functions.

Python uses the **Timsort** algorithm under the hood, which has a time complexity of $O(n \log n)$ in the worst/average cases, $O(n)$ in the best case, and is stable.

### 1. In-Place Sorting: `list.sort()`

When we want to sort a list in-place (mutating the original list and returning `None`), we use the `.sort()` method on the list object.

**Usage:**
```python
arr = [5, 2, 9, 1, 5, 6]
arr.sort()
print(arr)  # Output: [1, 2, 5, 5, 6, 9]
```

### 2. Returning a New Sorted List: `sorted()`

When we want to sort any iterable (such as a list, tuple, dictionary, set, or string) and get a new sorted list back without modifying the original iterable, we use the global `sorted()` function.

**Usage:**
```python
arr = [5, 2, 9, 1, 5, 6]
sorted_arr = sorted(arr)
print(sorted_arr)  # Output: [1, 2, 5, 5, 6, 9]
print(arr)         # Output: [5, 2, 9, 1, 5, 6] (original remains unmodified)
```
