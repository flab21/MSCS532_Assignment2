# benchmark.py
# MSCS 532 - Assignment 2
# Runs merge sort and both quick sort versions on sorted, reverse
# sorted, and random data. Records execution time and peak memory.
#
# Timing and memory are measured in two separate passes because
# tracemalloc slows the code down and would pollute the time numbers.

import random
import time
import tracemalloc

import matplotlib
matplotlib.use("Agg")  # save to file, no display needed
import matplotlib.pyplot as plt

from merge_sort import merge_sort
from quick_sort import quick_sort

SIZES = [1000, 5000, 10000]
DATASETS = ["sorted", "reverse", "random"]


def make_data(kind, n):
    """Builds a test list of the given kind and size."""
    if kind == "sorted":
        return list(range(n))
    elif kind == "reverse":
        return list(range(n, 0, -1))
    else:
        return [random.randint(0, n) for _ in range(n)]


# each algorithm gets a name and a function that takes a list
ALGORITHMS = {
    "Merge Sort": lambda a: merge_sort(a),
    "Quick Sort (naive)": lambda a: quick_sort(a, "naive"),
    "Quick Sort (random)": lambda a: quick_sort(a, "random"),
}


def time_run(func, data):
    """Returns execution time in seconds for one run."""
    arr = list(data)  # copy so every run gets fresh input
    start = time.perf_counter()
    func(arr)
    return time.perf_counter() - start


def memory_run(func, data):
    """Returns peak memory in KB for one run."""
    arr = list(data)
    tracemalloc.start()
    func(arr)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024


def main():
    random.seed(42)  # same random dataset every time the script runs

    # results[algorithm][dataset] = list of times, one per size
    results = {name: {d: [] for d in DATASETS} for name in ALGORITHMS}

    print("=== Execution time (seconds) ===")
    header = f"{'Algorithm':<22}{'Dataset':<10}" + "".join(f"{'n=' + str(s):>12}" for s in SIZES)
    print(header)
    print("-" * len(header))

    for name, func in ALGORITHMS.items():
        for kind in DATASETS:
            row = []
            for n in SIZES:
                data = make_data(kind, n)
                t = time_run(func, data)
                row.append(t)
                results[name][kind].append(t)
            times = "".join(f"{t:>12.4f}" for t in row)
            print(f"{name:<22}{kind:<10}{times}")

    print()
    print("=== Peak memory (KB), random data ===")
    for name, func in ALGORITHMS.items():
        for n in SIZES:
            data = make_data("random", n)
            kb = memory_run(func, data)
            print(f"{name:<22}n={n:<8}{kb:>10.1f} KB")

    # one subplot per dataset type
    fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharey=True)
    for ax, kind in zip(axes, DATASETS):
        for name in ALGORITHMS:
            ax.plot(SIZES, results[name][kind], marker="o", label=name)
        ax.set_title(kind + " data")
        ax.set_xlabel("input size n")
        ax.set_yscale("log")
    axes[0].set_ylabel("time (seconds, log scale)")
    axes[0].legend()
    plt.tight_layout()
    plt.savefig("performance.png", dpi=150)
    print()
    print("Graph saved to performance.png")


if __name__ == "__main__":
    main()
