import random
import sys

from quicksort import QuickSort


class RandomizedQuickSort(QuickSort):
    """
    Randomized Quicksort: identical to the deterministic QuickSort except
    the pivot is chosen at random from the current subarray.

    Only the two partition methods are overridden: each swaps a random element
    into the pivot slot (last for Lomuto, first for Hoare), then calls the
    parent's partition. sort() and sortHoare() are inherited and become
    randomized automatically.
    """

    def _partition(self, arr, lo, hi):
        # Choose a random pivot from the subarray, move it to the end, then run
        # the inherited Lomuto partition.
        r = random.randint(lo, hi)
        arr[r], arr[hi] = arr[hi], arr[r]
        return super()._partition(arr, lo, hi)

    def _hoarePartition(self, arr, lo, hi):
        # Choose a random pivot from the subarray, move it to the front, then
        # run the inherited Hoare partition.
        r = random.randint(lo, hi)
        arr[r], arr[lo] = arr[lo], arr[r]
        return super()._hoarePartition(arr, lo, hi)


def main():
    # Read comma-separated numbers from stdin and print them sorted ascending
    # using the randomized (Lomuto) Quicksort.
    text = sys.stdin.read()
    numbers = [int(x) for x in text.split(",")]
    sortedNumbers = RandomizedQuickSort().sort(numbers)
    print(",".join(str(n) for n in sortedNumbers))


if __name__ == "__main__":
    main()
