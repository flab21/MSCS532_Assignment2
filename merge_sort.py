# merge_sort.py
# MSCS 532 - Assignment 2
# Merge Sort implementation (divide and conquer)
# Recurrence: T(n) = 2T(n/2) + Theta(n)


def merge_sort(arr):
    """Sorts a list using merge sort. Returns a new sorted list."""
    # Base case: a list of 0 or 1 elements is already sorted
    if len(arr) <= 1:
        return arr

    # Divide: split the list in half
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Conquer: merge the two sorted halves back together
    return merge(left, right)


def merge(left, right):
    """Merges two sorted lists into one sorted list."""
    result = []
    i = 0
    j = 0

    # Compare the front of each list and take the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # One list ran out, so copy whatever is left from the other
    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    # quick sanity check
    test = [5, 2, 9, 1, 5, 6]
    print("before:", test)
    print("after: ", merge_sort(test))
