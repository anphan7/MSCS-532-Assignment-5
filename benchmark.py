import random
import sys
import time

from quicksort import QuickSort
from randomized_quicksort import RandomizedQuickSort

# Our _quicksort caps its recursion depth at O(log n), but we still raise the
# limit to leave generous headroom for the deepest expected splits.
sys.setrecursionlimit(1 << 20)

# Input sizes for the head-to-head comparison. We keep the top size modest on
# purpose: the deterministic variants are O(n^2) on sorted/reverse input, so a
# very large n would take minutes. These sizes make the quadratic blow-up
# clearly visible while still finishing quickly.
SIZES = [1000, 2000, 4000, 8000]

# The four variants under test: two partition schemes x two pivot strategies.
# Deterministic variants come from QuickSort; randomized from RandomizedQuickSort.
_det = QuickSort()
_rnd = RandomizedQuickSort()
VARIANTS = [
    ("Lomuto-D", _det.sort),
    ("Hoare-D", _det.sortHoare),
    ("Lomuto-R", _rnd.sort),
    ("Hoare-R", _rnd.sortHoare),
]


def makeInput(size, distribution):
    # Build the three input distributions the assignment asks for.
    base = list(range(size))
    if distribution == "sorted":
        return base                 # ascending: deterministic worst case
    if distribution == "reverse":
        return base[::-1]           # descending: also a worst case
    data = base[:]
    random.shuffle(data)            # random permutation: average case
    return data


def timeSort(method, data):
    # Time one sort on a fresh copy so every variant sees identical input.
    arr = data[:]
    start = time.perf_counter()
    method(arr)
    return time.perf_counter() - start


def main():
    random.seed(42)                 # reproducible inputs and pivot choices
    distributions = ["random", "sorted", "reverse"]

    header = f"{'Distribution':<12}{'Size':>8}"
    for name, _ in VARIANTS:
        header += f"{name:>12}"
    print(header)

    for distribution in distributions:
        for size in SIZES:
            data = makeInput(size, distribution)
            row = f"{distribution:<12}{size:>8}"
            for _, method in VARIANTS:
                elapsed = timeSort(method, data)
                row += f"{elapsed * 1000:>10.2f}ms"
            print(row)


if __name__ == "__main__":
    main()
