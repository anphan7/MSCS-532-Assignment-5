# Assignment 5 — Quicksort

Deterministic and randomized Quicksort, their complexity analysis, and an
empirical comparison across input distributions.

- `quicksort.py` — the deterministic `QuickSort` class with two partition
  schemes: `sort` (Lomuto, last-element pivot) and `sortHoare` (Hoare,
  first-element pivot). In-place; the driver recurses on the smaller side to
  keep stack depth O(log n).
- `randomized_quicksort.py` — `RandomizedQuickSort`, a subclass of
  `QuickSort` that overrides only the pivot choice (a random element from the
  subarray), giving randomized `sort` and `sortHoare`.
- `benchmark.py` — times all four variants (deterministic + randomized, both
  schemes) on random, sorted, and reverse-sorted input at sizes 1k/2k/4k/8k.
- `analysis.txt` — full complexity analysis, randomization discussion, and
  the benchmark results with commentary.
- `tests/` — 50 reproducible test cases (`generate_tests.py`) and a runner
  (`run_tests.py`) that checks all four variants against expected output.

## How to Run

```
echo "5,2,9,1,7,3" | python3 quicksort.py              # deterministic (Lomuto)
echo "5,2,9,1,7,3" | python3 randomized_quicksort.py   # randomized (Lomuto)
python3 benchmark.py                                    # timing comparison
python3 tests/run_tests.py                              # runs the 50 test cases
```

Python 3, no dependencies. Run from within this folder.

## Summary of Findings

- Best and average case are O(n log n); worst case is O(n^2). The O(n)
  partition cost is fixed per level, so the only thing that varies is the
  number of levels: balanced splits give O(log n) levels, fully
  unbalanced splits give O(n).
- Both deterministic schemes (Lomuto last-element, Hoare first-element)
  hit their O(n^2) worst case on sorted and reverse-sorted input. Lomuto's
  sorted time grows from ~32ms (n=1,000) to ~2,151ms (n=8,000) — roughly
  quadratic.
- Lomuto vs Hoare: same O(n log n)/O(n^2) bounds, but Hoare is ~2x faster
  in the worst case (sorted 8k: ~937ms vs ~2,151ms) because it does far
  fewer swaps. The scheme changes the constant factor, not the asymptotics.
- Randomization does not change the bounds but removes their dependence on
  input order: expected time is O(n log n) for every input. Both randomized
  variants stay ~9ms at n=8,000 on the same sorted data — over 100x faster
  than deterministic.
- Space is O(log n): in-place partition plus a stack bounded by recursing
  on the smaller partition.
