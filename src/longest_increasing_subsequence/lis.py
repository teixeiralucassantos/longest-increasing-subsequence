"""Longest increasing subsequence (LIS), built from scratch, in
O(n log n) via the patience-sorting technique: maintains a list of
"tails", where `tails[k]` is the smallest possible value that ends
an increasing subsequence of length k+1 seen so far. Each new value
either extends the longest subsequence found so far, or replaces
the first tail at least as large as itself (via binary search) -
improving that length's tail without ever removing a chance at a
longer subsequence later."""

from __future__ import annotations

__all__ = ["lis_length", "lis"]


def _lower_bound(tails: list, value) -> int:
    """The leftmost index in `tails` (which is always kept sorted)
    where `value` could be inserted without disturbing the sorted
    order - standard binary search, used here to find, in
    O(log n), the first tail that `value` is small enough to
    improve."""
    low, high = 0, len(tails)
    while low < high:
        mid = (low + high) // 2
        if tails[mid] < value:
            low = mid + 1
        else:
            high = mid
    return low


def lis_length(values: list) -> int:
    """The length of the longest strictly increasing subsequence
    of `values`."""
    tails = []
    for value in values:
        position = _lower_bound(tails, value)
        if position == len(tails):
            tails.append(value)
        else:
            tails[position] = value
    return len(tails)


def lis(values: list) -> list:
    """One actual longest strictly increasing subsequence of
    `values` (there can be multiple of the same maximum length;
    this returns one of them).

    Alongside the tails array, `tail_indices[k]` tracks the index
    (into `values`) of the element currently ending the best-known
    subsequence of length k+1, and `predecessors[i]` records the
    index that came immediately before `values[i]` in whatever
    subsequence it was placed into - together these let the actual
    subsequence be reconstructed by walking predecessors backward
    from the end of the longest one found, rather than only
    knowing its length.
    """
    if not values:
        return []

    tails: list = []
    tail_indices: list[int] = []
    predecessors: list[int] = [-1] * len(values)

    for i, value in enumerate(values):
        position = _lower_bound(tails, value)
        if position == len(tails):
            tails.append(value)
            tail_indices.append(i)
        else:
            tails[position] = value
            tail_indices[position] = i

        if position > 0:
            predecessors[i] = tail_indices[position - 1]

    result = []
    index = tail_indices[-1]
    while index != -1:
        result.append(values[index])
        index = predecessors[index]
    result.reverse()
    return result
