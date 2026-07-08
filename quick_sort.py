# quick_sort.py
# MSCS 532 - Assignment 2
# Quick Sort with two pivot strategies:
#   1. naive  - always uses the last element as the pivot
#   2. random - picks a random element as the pivot
# Average case recurrence: T(n) = 2T(n/2) + Theta(n)
# Worst case recurrence:   T(n) = T(n-1) + Theta(n)  -> Theta(n^2)
# The naive pivot hits the worst case on sorted and reverse sorted input.

import random
import sys

# The naive version recurses about n deep on sorted input, so the
# default limit of 1000 is not enough. Raising it lets the O(n^2)
# behavior show up in the timing instead of just crashing.
sys.setrecursionlimit(30000)


def quick_sort(arr, pivot_strategy="random"):
    """Sorts a list in place using quick sort.

    pivot_strategy is either "naive" (last element) or "random".
    """
    _quick_sort(arr, 0, len(arr) - 1, pivot_strategy)
    return arr


def _quick_sort(arr, low, high, pivot_strategy):
    if low < high:
        # Divide: partition puts the pivot in its final spot
        p = partition(arr, low, high, pivot_strategy)
        # Conquer: recursively sort the two sides
        _quick_sort(arr, low, p - 1, pivot_strategy)
        _quick_sort(arr, p + 1, high, pivot_strategy)


def partition(arr, low, high, pivot_strategy):
    """Lomuto partition. Returns the final index of the pivot."""
    if pivot_strategy == "random":
        # swap a random element into the last position, then
        # partition works the same as the naive version
        r = random.randint(low, high)
        arr[r], arr[high] = arr[high], arr[r]

    pivot = arr[high]
    i = low - 1

    # move everything smaller than the pivot to the left side
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # put the pivot between the two sides
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    # quick sanity check for both strategies
    test1 = [5, 2, 9, 1, 5, 6]
    test2 = list(test1)
    print("naive: ", quick_sort(test1, "naive"))
    print("random:", quick_sort(test2, "random"))
