import sys


class QuickSort:
    """
    Deterministic Quicksort with two partition schemes (Lomuto and Hoare).
    Both sort the list in place and share one recursion driver;
    The partition step and the recursion boundaries are different.
    """

    def sort(self, arr):
        # Deterministic Quicksort, Lomuto partition, pivot = last element.
        self._quicksort(arr, 0, len(arr) - 1, scheme="lomuto")
        return arr

    def sortHoare(self, arr):
        # Deterministic Quicksort, Hoare partition, pivot = first element.
        self._quicksort(arr, 0, len(arr) - 1, scheme="hoare")
        return arr

    # ---- recursion driver -------------------------------------------------

    def _quicksort(self, arr, lo, hi, scheme):
        # Sort the items in the array from left to right in place.
        #
        # We recurse into the smaller partition and loop on the larger one
        #  which bounds recursion depth to O(log n)
        # even for a bad pivot -- a bad pivot then costs slow O(n^2) TIME but
        # never a stack overflow.
        while lo < hi:
            if scheme == "hoare":
                # Find the pivot
                # Hoare returns a split point p, continue to recurse on [lo..p] and [p+1..hi].
                p = self._hoarePartition(arr, lo, hi)
                leftLo, leftHi = lo, p
                rightLo, rightHi = p + 1, hi
            else:  # lomuto
                # Find the pivot and return the final index
                # recursve on [lo..p-1] and [p+1..hi].
                p = self._partition(arr, lo, hi)
                leftLo, leftHi = lo, p - 1
                rightLo, rightHi = p + 1, hi

            # Recurse on whichever side is smaller; loop on the larger side.
            if (leftHi - leftLo) < (rightHi - rightLo):
                self._quicksort(arr, leftLo, leftHi, scheme)
                lo, hi = rightLo, rightHi
            else:
                self._quicksort(arr, rightLo, rightHi, scheme)
                lo, hi = leftLo, leftHi

    # ---- partition schemes --------

    def _partition(self, arr, lo, hi):
        # Lomuto scheme using arr[hi] as the pivot. Single left-to-right scan.
        pivot = arr[hi]
        # index of smaller element and indicates the right position of pivot found so far
        i = lo - 1
        # Each time we find an element <= pivot, grow that region by one swap.
        for j in range(lo, hi):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        # Drop the pivot right after we found the partion that <= than the pivot
        arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
        return i + 1

    def _hoarePartition(self, arr, lo, hi):
        # Hoare scheme using arr[lo] as the pivot. Two pointers move inward
        # from both ends and swap out-of-place pairs. It does fewer swaps than
        # Lomuto but does NOT place the pivot in its final position -- it
        # returns a split index j instead.
        pivot = arr[lo]
        i = lo - 1
        j = hi + 1
        while True:
            # Move i right past everything already < pivot.
            i += 1
            while arr[i] < pivot:
                i += 1
            # Move j left past everything already > pivot.
            j -= 1
            while arr[j] > pivot:
                j -= 1
            # Pointers meet: j is the split point.
            if i >= j:
                return j
            # if arr[i] >= pivot and arr[j] <= pivot are on the wrong sides; swap.
            arr[i], arr[j] = arr[j], arr[i]


def main():
    # Read comma-separated numbers from stdin and print them sorted ascending.
    text = sys.stdin.read()
    numbers = [int(x) for x in text.split(",")]
    sortedNumbers = QuickSort().sort(numbers)
    print(",".join(str(n) for n in sortedNumbers))


if __name__ == "__main__":
    main()
