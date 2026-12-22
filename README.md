# longest-increasing-subsequence

Longest increasing subsequence (LIS), built entirely from scratch,
in O(n log n) via the patience-sorting technique - a significant
improvement over the more commonly taught O(n²) dynamic-programming
approach, useful for problems like finding the longest genuinely
improving run within a noisy sequence of values.

## Decisions worth knowing

- **A `tails` array tracks, for each possible subsequence length,
  the smallest value that could end a subsequence of that length
  so far** - not the subsequence itself, just its smallest usable
  final value. Keeping that value as small as possible gives future
  elements the best possible chance of extending it, which is what
  makes the greedy replace-or-extend step correct.
- **Each new value is placed via binary search for the first tail
  at least as large as itself** (`O(log n)` per element, `O(n log
  n)` overall): if it is larger than every current tail, it extends
  the longest subsequence found so far; otherwise it replaces that
  tail, improving that length's ending value without invalidating
  anything already found.
- **Reconstructing the actual subsequence (not just its length)
  needs a second piece of bookkeeping**: `tail_indices[k]` records
  which original index currently holds that length's best tail, and
  `predecessors[i]` records what came immediately before `values[i]`
  when it was placed. Walking predecessors backward from the end of
  the longest subsequence found reconstructs the real sequence of
  elements, something the tails array alone - which only stores
  values, not provenance - cannot do by itself.

## Usage

```python
from longest_increasing_subsequence import lis_length, lis

lis_length([10, 9, 2, 5, 3, 7, 101, 18])   # 4
lis([10, 9, 2, 5, 3, 7, 101, 18])          # [2, 3, 7, 18]
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: the classic textbook
example, edge cases (empty, fully increasing, fully decreasing), a
direct performance comparison against brute-force O(n²) DP on 5000
elements (patience sorting ran roughly 300x faster while agreeing
on the exact length), and 300 random lists all matching brute force
with valid returned subsequences.

- `test_many_random_lists_match_a_brute_force_dp_on_length_and_produce_valid_subsequences`
  and the demo's larger-scale version are the strongest available
  correctness checks - confirming not just that the reported length
  is right, but that the actual subsequence returned is genuinely
  strictly increasing and a real subsequence of the input.

## Known limitations

- "Increasing" here means strictly increasing (equal adjacent
  values don't extend the subsequence); a non-strict variant
  (allowing repeated values) would need a different binary-search
  bound (upper bound instead of lower bound) and is not provided.
- When multiple longest increasing subsequences of the same maximum
  length exist, `lis` returns only one of them (determined by which
  elements happened to update which tail position), not all of
  them.
