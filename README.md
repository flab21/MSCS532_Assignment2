# MSCS532_Assignment2

Divide-and-conquer sorting algorithms for Assignment 2.

## Files

- `merge_sort.py` - merge sort implementation
- `quick_sort.py` - quick sort with a naive (last element) pivot and a random pivot
- `benchmark.py` - times all three versions on sorted, reverse sorted, and random data, measures peak memory, and saves a graph to `performance.png`

## How to run

```
python merge_sort.py
python quick_sort.py
python benchmark.py
```

Requires matplotlib for the graph (`pip install matplotlib`).

## Summary of results

Merge sort ran in about the same time on every dataset. Quick sort with the naive pivot slowed down badly on sorted and reverse sorted input because every partition is maximally unbalanced, which is the Theta(n^2) worst case. The random pivot version stayed close to merge sort on all inputs. Merge sort used the most memory since it allocates new lists during merging, while both quick sort versions sort in place.
