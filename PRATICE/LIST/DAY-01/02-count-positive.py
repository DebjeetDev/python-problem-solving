"""
Practice 02: Count Positive Numbers

Problem:
Given a list of integers, return how many numbers are
strictly greater than zero.

Count each occurrence separately, including duplicates.
For an empty list, return 0.

Example:
Input: [4, -2, 0]
Output: 1
"""


def count_positive(numbers: list[int]) -> int:
    """Return the count of numbers strictly greater than zero."""
    count = 0

    for num in numbers:
        if num > 0:
            count += 1

    return count


# Test cases
print(count_positive([4, -2, 0, 7, -1]))  # Expected: 2
print(count_positive([]))  # Expected: 0
print(count_positive([0, -3, -8]))  # Expected: 0
print(count_positive([2, 2, 2]))  # Expected: 3
