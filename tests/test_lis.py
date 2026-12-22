import random

from longest_increasing_subsequence import lis, lis_length


def _is_strictly_increasing(seq: list) -> bool:
    return all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))


def _is_subsequence(seq: list, values: list) -> bool:
    it = iter(values)
    return all(x in it for x in seq)


def _brute_force_length(values: list) -> int:
    n = len(values)
    if n == 0:
        return 0
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if values[j] < values[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


class TestLisLength:
    def test_a_known_example(self):
        assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4

    def test_an_empty_list_has_length_zero(self):
        assert lis_length([]) == 0

    def test_a_single_element_has_length_one(self):
        assert lis_length([5]) == 1

    def test_all_equal_elements_have_length_one_since_the_sequence_must_be_strictly_increasing(self):
        assert lis_length([7, 7, 7, 7]) == 1

    def test_an_already_fully_increasing_list_has_length_equal_to_itself(self):
        assert lis_length([1, 2, 3, 4, 5]) == 5

    def test_a_fully_decreasing_list_has_length_one(self):
        assert lis_length([5, 4, 3, 2, 1]) == 1


class TestLis:
    def test_a_known_example_returns_a_valid_longest_subsequence(self):
        result = lis([10, 9, 2, 5, 3, 7, 101, 18])
        assert len(result) == 4
        assert _is_strictly_increasing(result)
        assert _is_subsequence(result, [10, 9, 2, 5, 3, 7, 101, 18])

    def test_an_empty_list_returns_an_empty_subsequence(self):
        assert lis([]) == []

    def test_the_returned_subsequence_length_always_matches_lis_length(self):
        values = [3, 10, 2, 1, 20]
        assert len(lis(values)) == lis_length(values)


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_a_brute_force_dp_on_length_and_produce_valid_subsequences(self):
        """The core correctness property: lis_length's O(n log n)
        answer must match a straightforward O(n^2) brute-force DP,
        and the actual subsequence lis returns must genuinely be
        both strictly increasing and a real subsequence of the
        original list, with exactly the reported length - together
        these confirm the patience-sorting approach isn't just
        getting the length right by coincidence."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 15)
            values = [rng.randint(0, 10) for _ in range(n)]

            expected_length = _brute_force_length(values)
            assert lis_length(values) == expected_length

            subsequence = lis(values)
            assert len(subsequence) == expected_length
            assert _is_strictly_increasing(subsequence)
            assert _is_subsequence(subsequence, values)
